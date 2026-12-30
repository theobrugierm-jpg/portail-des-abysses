# Portail des Abysses : règles du projet

**Depuis le 20/12/2026, le projet est une plateforme d'histoire** : une carte interactive du continent de Varennes
(royaumes > régions > lieux) où l'on lit les scènes écrites par Théo. Le jeu gacha est archivé dans `jeu/`.
Échanges en français, tutoiement. Théo débute en code : avancer par petites étapes et expliquer simplement ce qui change.

## Plateforme (racine du site)

| Fichier | Contenu |
|---|---|
| `index.html` | Page de la plateforme et ordre de chargement des scripts (un `<script>` par texte) |
| `plateforme/style.css` | Tout le style (carte, fiches, lieux, livre) |
| `plateforme/donnees/atlas.js` | Généré par `outils/plateforme/generer_atlas.py` : royaumes, régions, lieux, zones cliquables. Ne pas modifier à la main |
| `plateforme/sources/` | `atlas-varennes.md` (texte de l'atlas ; ◇ = lieu nouveau, nom et texte à relire par Théo), `lieux-v6.json` (positions) et `zones-v6.json` (régions cliquables), ces deux-là écrits par `carte_v6.py` : sources de `atlas.js` |
| `plateforme/donnees/lieux.js` | À la main : intro du continent, couleurs, portraits (`PERSOS`), lieux avec image et bâtiments cliquables (`SCENES`), intérieurs (`INTERIEURS`) |
| `plateforme/textes/*.js` | Un fichier par scène : `LIVRE({id, titre, lieux: ['lieu' ou 'lieu/bâtiment'], corps})`. Images : `[[image: chemin \| légende \| objet]]` |
| `plateforme/js/carte.js` | Zoom animé, zones surlignées, icônes des lieux |
| `plateforme/js/lieu.js` | Vue d'une image à visiter : village ou ville (Champirault, Combe-aux-Hêtres, Fondebraise, Roc-aux-Cerfs) ou intérieur (maison d'Elodie, maison de Lisa, marché, Rue des Forges et Grande Place de Fondebraise…) |
| `plateforme/js/livre.js` | Registre des textes, mise en forme, lecture page par page |
| `plateforme/js/app.js` | Navigation par l'adresse (`#/` menu, `#/credits` crédits, `#/monde` carte, `#/royaume/région/lieu/bâtiment?livre=id`, `#/aventure` parties, `#/aventure/1` partie 1) et fiches du panneau |
| `plateforme/js/menu.js` | Menu d'accueil (Aventure d'Elodie ou Exploration du monde) et écran des trois parties : reprise, nouvelle partie, suppression avec confirmation (Théo, 27/12/2026) |
| `plateforme/js/film.js` | Lecteur des scènes animées (pause, ralenti, relecture), planche WebP ou vidéo MP4, ouvert par `?film=id` |
| `plateforme/js/tableau.js` | Scène animée jouée directement dans le décor de l'aventure (décors de `prologue.js` avec `film`, `boucle`, `bas`, `dedans`, `places`) ; avec « animations réduites », le lecteur habituel s'ouvre |
| `plateforme/js/aventure.js` | Moteur de l'aventure à choix (`#/aventure/1` à `3`) : décors, dialogues, choix, promenade, cahier, sauvegarde automatique à chaque écran dans `localStorage` (clés `varennes.aventure.partie1` à `partie3` ; l'ancienne clé `varennes.aventure.v1` est rangée dans la première place libre). Ne jamais renommer l'`id` d'une `ETAPE` publiée : les parties arrêtées là deviendraient illisibles |
| `plateforme/aventures/*.js` | Texte de l'aventure : `AVENTURE({...})` (personnages, décors) et une `ETAPE({...})` par moment. Mode d'emploi en tête de `prologue.js`. `gestes.js` : ce que font personnages et objets pendant qu'on lit (`[[geste: …]]`) |
| `plateforme/js/plein-ecran.js` | Plein écran : boutons `data-plein`, touche F, automatique à l'ouverture d'une partie sauf si le joueur en est sorti (clé `varennes.plein`). Pendant une partie, la barre du site est cachée (`en-jeu`) (Théo, 28/12/2026) |
| `plateforme/js/sons.js` | Moteur des sons et de la musique (Web Audio, rien avant le premier clic, bouton Son et touche M) |
| `plateforme/aventures/sons.js` | Ce qu'on entend et quand : ambiances par décor, gestes, films, musiques, forces (réglées avec Théo le 28/12/2026) |
| `plateforme/sons/` | Sons et musiques en MP3 rangés dans des `.js` (marchent en double-cliquant), fabriqués par `outils/sons/sons.py` et `musique.py` ; `ecoute.html` = page d'écoute |
| `plateforme/films/` | Une planche WebP par scène animée (toutes les images côte à côte), ou un MP4 pour une scène longue, et son affiche |
| `plateforme/img/` | Carte sans noms, images des lieux, portraits, objets, vignettes des scènes |

- Ajouter une scène : créer `plateforme/textes/<id>.js`, l'ajouter dans `index.html`. Le texte de Théo est recopié tel quel.
- Ajouter un lieu avec image : déposer l'image sans noms dans `plateforme/img/lieux/`, décrire ses bâtiments dans `SCENES`. Version animée facultative : WebP en boucle dans `animee` (exemples : Fondebraise, Combe-aux-Hêtres).
- Ajouter un intérieur : image dans `plateforme/img/interieurs/`, zones dans `INTERIEURS`, puis `interieur: 'clé'` sur le bâtiment. Une pièce peut elle-même ouvrir un autre intérieur. Gros plan en plein air (exemples : le marché, la Rue des Forges et la Grande Place de Fondebraise) : même principe, image dans `plateforme/img/lieux/` et `dehors: true`. `vers: 'adresse'` relie deux quartiers entre eux.
- Modèle de village complet : Roc-aux-Cerfs. Huit zones ouvrent leur propre image (maison de Lisa sur deux niveaux, auberge, chasseurs, facteur d'arcs, cave, place, bergerie, belvédère), toutes animées (`outils/village/vie.py` pour les mouvements, `animer.py` pour la boucle). Scripts dans `outils/village/` (`*_roc.py`, liste dans son `LISEZMOI.md`).
- Ajouter une scène animée : déposer la planche et l'affiche dans `plateforme/films/`, la décrire dans `FILMS` (`donnees/lieux.js`) avec le lieu ou le bâtiment dans `lieu`. Exemples : « Elodie fend la bûche », sur sa maison ; « Le duel au crépuscule », sur la fiche de la Clairière du Couchant ; « L'attaque du loup », dans la forêt de Combe-aux-Hêtres. Scène longue (plus de 20 s) : un MP4 dans `video` à la place de `planche` et `colonnes`, réduit à 640×360 (`-vf scale=640:360:flags=neighbor -crf 22 -g 45 -movflags +faststart`). Exemple : « Et si… Lisa contre Samson », sur la fiche de la Clairière Grise.
- Ardance est un État militaire (Théo, 22/12/2026) : toujours des soldats visibles dans ses villes. Au cœur d'une ville, pas de montagne en fond : des maisons tout autour.
- **Aventure d'Elodie** (jeu à choix, prologue du 27/12/2026, dialogues de Claude corrigés par Théo le 27/12/2026) : les branches se rejoignent, pas de points affichés, les choix se lisent dans le cahier d'Elodie. Tout ce que le texte décrit est animé (Théo, 27/12/2026) : `[[geste: …]]` décrit dans `plateforme/aventures/gestes.js`, dessins dans `outils/aventure/gestes.py` (personnages) et `objets.py` (objets, « souvenirs » encadrés pour ce qu'on raconte) ; dans un gros plan, `entree` d'un décor (`diner.py`). Inventaire (Théo, 27/12/2026) : `objets` et `depart` dans `prologue.js`, `[[objet: +id]]`, `-id` ou `id=état`, image 64×64 dans `plateforme/img/aventure/objets/` ; tout objet donné à Elodie y entre. Après un changement de choix, mettre à jour `outils/aventure/prologue-choix.mmd` et le diagramme du Drive. Ajouter un moment : une `ETAPE` dans `plateforme/aventures/`, avec `choix`, `carte` ou `vers`. Tout personnage qui parle à Elodie est visible à l'écran (Théo, 27/12/2026). L'objet dont parle le texte doit se voir dans le décor. Publier chapitre par chapitre, sans rien révéler de la suite dans le dépôt. La magie de gravité d'Elodie est connue d'elle et des siens : c'est son potentiel qui commence à déborder (Théo, 27/12/2026). Un dialogue se passe dans le lieu, vu de l'intérieur, personnages posés au sol (`places` dans les décors). Aucun personnage coupé par le bord, quelle que soit la forme de la fenêtre (Théo, 27/12/2026 ; `zone` et `caler` dans `tableau.js`). L'aventure est faite pour l'ordinateur : ne plus contrôler l'affichage sur téléphone (Théo, 27/12/2026). Passages : court fondu au noir quand on change de lieu ou de moment, fondu léger dans le même `lieu`, aucun fondu avant ou après une scène animée (`aventure.js`). Un geste décrit par le texte se voit : `poses` d'un décor (exemple : le père affûte la hache, `outils/pere-elodie/affute.py`). Le dîner est un gros plan sur la table (`outils/aventure/diner.py`, neuf versions selon le moment et les choix, et courtes scènes : le père tape sur la table, sort chercher la hache d'Elodie, Lisa trace la semelle…). Courte scène dans le même décor : la décrire dans `films` de `prologue.js` (`ips`), avec un décor `film` et `fixe: true` avant, une boucle après. Images : `outils/aventure/decors_dialogue.py` (lavoir, auberge, scierie, halle, grande salle, animés) et `images_prologue.py` (demande scipy).
- Le bas de l'écran vit comme le reste (Théo, 28/12/2026) : pendant un dialogue, l'image remonte et montre le sol sous la scène. Une planche contient donc ce sol dessiné et animé, image par image (`sol: true`, `sous` = nombre de rangées), jamais un miroir figé. Pour la clairière et la forêt du loup : `outils/aventure/sol_films.py`. Une planche ou une image déjà publiée dont la taille change prend un `?v=2` dans son adresse.
- Tailles de l'aventure et du menu en `calc(n * var(--u))`, pas en `px` : `--u` grossit textes et boutons sur les grands écrans. Contrôler en 1512×982, 1920×1080, 2560×1440 et 1700×1530.
- **Chapitre 1 « La première faille »** (validé par Théo le 28/12/2026) : `chapitre-1.js` (scènes 1 et 2) et `chapitre-1-suite.js` (3 à 6), choix dans `outils/aventure/chapitre-1-choix.mmd`. Une `ETAPE` garde un `id` unique d'un chapitre à l'autre (la console signale les doublons). Ne pas ajouter d'ordre `[[…]]` dans une étape publiée : cela décale les parties sauvegardées ; passer par les gestes.
- **Chapitre 2 « Sur les traces de Clem »** (validé par Théo le 29/12/2026) : `chapitre-2.js` (scènes 1 à 3), `chapitre-2-suite.js` (4 à 6), `chapitre-2-sons.js`, choix dans `outils/aventure/chapitre-2-choix.mmd`. `chapitre-2-films.js` est généré par `outils/aventure/films_chapitre_2.py` (101 scènes de 560×308, coupées en planches de 64 images, `plateforme/films/c2-*.webp`). Chaque scène donne trois décors : `nom` (se joue pendant qu'on lit), `nom-la` (reprend sa boucle), `nom-film` (attend `[[film: c2-nom]]`). Une zone (`LIEUX_2`) de plus de 470 colonnes laisse un vide en haut des écrans 16:10. Conditions : `A et B`, `non A`. Tobie et Elodie se vouvoient.
- **Pensées d'Elodie** (Théo, 29/12/2026) : elle seule pense à voix haute, à la première personne, au présent, en italique (`*…*` sur toute la ligne). Une ou deux par scène, aux moments forts, et qui changent selon les choix encore pesants. Une pensée apporte un doute, un souvenir ou un non-dit, jamais l'explication de ce qu'on voit. Pas d'échanges de deux mots en ping-pong.
- **Scènes bien lisses** (Théo, 29/12/2026) : une boucle se referme sans saut (vent, eau, étoiles et lucioles font un nombre entier de tours : `BOUCLE` dans `outils/duel/couchant.py`, 64 images au gué). `tableau.js` ouvre les planches d'avance, ne saute jamais d'image et fait glisser le cadrage entre deux scènes du même `lieu`. L'image ne bouge jamais d'un coup vers le haut ou le bas : quand la bulle s'efface avant une scène, le cadre glisse d'abord, l'action part ensuite (`installer`). La hauteur d'une rangée de planche compte le sol dessiné, y compris quand `sous` est écrit dans le décor et pas dans le film : contrôle avec `outils/aventure/controle_scenes.js`. D'une scène à l'autre, fondu de 0,2 s qui cache l'herbe déplacée. Bruits de pas : calés sur les foulées dessinées, rien après l'arrêt. Dans une vue du village, tous les habitants ont le même dessin et bougent (`outils/crete/gens.py`). Un personnage qui change de place se lève et marche à l'écran, sans coupure (exemple : `approche` dans `outils/duel/dialogues.py`).
- **Sons** (Théo, 28/12/2026) : ambiances très discrètes, pas à peine audibles, ni grincement ni souffle continu. En ville, la musique est l'ambiance principale. Musique rare, à placer sur les grands moments : `SONS.musiques` par décor ou `[[musique: nom]]`, `[[musique]]` pour le silence. Le Bosquet reste sans ambiance.
- **Crédits** (`#/credits`, dans `menu.js`) : obligatoires pour toute œuvre CC BY ou OGA-BY affichée ou jouée ; y ajouter chaque nouvel emprunt.
- Changer l'atlas : modifier `atlas-varennes.md`, puis `python3 outils/plateforme/generer_atlas.py`. Déplacer ou ajouter un lieu, une région, une route : modifier `outils/carte/varennes_v6.py`, lancer `python3 outils/carte/carte_v6.py`, puis le générateur. Un jour de marche = 52 px ; ne pas éloigner les lieux de l'aventure autour de Combe-aux-Hêtres.

## Jeu gacha (archive, `jeu/`)

| Fichier | Contenu |
|---|---|
| `jeu/index.html` | Squelette de la page (en-tête, menu, conteneurs) et ordre de chargement des scripts |
| `jeu/css/style.css` | Tout le style visuel |
| `jeu/js/donnees.js` | Raretés et taux, éléments, bêtes invocables, les 6 apprentis |
| `jeu/js/pixel-art.js` | Dessin des sprites, icônes, `paintC` (contour teinté du style C) |
| `jeu/js/sauvegarde.js` | Partie de départ, sauvegarde `localStorage` (clé `portailAbysses.v2`) |
| `jeu/js/invocation.js` | Stats des unités et tirage gacha |
| `jeu/js/interface.js` | Écrans Accueil, Unités, Invocations, Donjon, fiches, animation d'invocation |
| `jeu/js/evenements.js` | Le seul écouteur de clics du jeu |
| `jeu/js/donjon-bosquet.js` | Donjon 1 : ennemis, étages, récompenses, dialogues de Lisa et Elodie |
| `jeu/js/combat.js` | Moteur de combat au tour par tour et son affichage |
| `jeu/js/demarrage.js` | Lancement du jeu |
| `jeu/js/sprites-betes.js`, `jeu/js/sprites-heros.js`, `jeu/js/sprites-da.js` | Données de sprites générées : ne pas lire ni modifier à la main (`sprites-da.js` = nouvelle DA, produit par `outils/sprites/integrer_da.py`) |

## Outils et bibliothèque

| Dossier | Contenu |
|---|---|
| `outils/GUIDE-CREATION.md` | **Point d'entrée des guides** : quel guide lire selon ce qu'on crée, dix règles communes, conseils écartés. Armes : `outils/armes/GUIDE-ARMES.md` ; lieux : `outils/village/GUIDE-LIEUX.md` ; sons : `outils/sons/GUIDE-SONS.md`. Contrôle : `outils/controle_lisibilite.py` (arme sur trois décors, lieu en gris) |
| `outils/moteur/` | **Moteur des décors vivants** (veille du 29/12/2026, à juger par Théo) : matières à six tons, quatre heures, vent, eau, plantes, contrôle des boucles ; exemples `essai_ruisseau.py` et `essai_vallee.py` (grand paysage, quatre heures, à juger par Théo), mode d'emploi `GUIDE-MOTEUR.md`. En ligne, seul son vent sert (camp, carrefour, montée : `outils/faille/souffle.py`) |
| `outils/labo/` | **Labo des sprites** (Théo, 29/12/2026) : page privée, jamais sur le site public, pour regarder, comparer, retoucher et coller des sprites. `construire.py` rassemble les images, `page/` = le code. Mode d'emploi et reprise des retouches : `outils/labo/LISEZMOI.md` |
| `outils/plateforme/` | `generer_atlas.py` : atlas et zones de la carte → `plateforme/donnees/atlas.js` |
| `outils/sprites/` | Scripts Python des anciens sprites (style C), `png_vers_grille.py` (PNG → données) et `integrer_da.py` (sprites validés → `jeu/js/sprites-da.js`) |
| `outils/sprites-ia/` | Sprites validés de la nouvelle DA (`lisa-f1..f4`, `lisa-pieces/`, `arc-lisa-f1..f4`, `elodie-f1..f4`, `elodie-anim`, `ormond-f1/f2`), `GUIDE.md`, `GUIDE-STYLE.md` (règles chiffrées), `style64.py`, `verif_style.py`, `planche_controle.py` (lisibilité et ressemblance entre personnages) |
| `outils/lisa/` | Lignée de Lisa, archère de cendre, choisie par Théo le 29/12/2026 : `lignee_finale.py` écrit les sprites, les arcs et les pièces de tenue. `modele/` = les mêmes dessins avant la cendre : `outils/loup/acteurs.py` et `heroines.py` s'en servent pour reconnaître cape, cheveux et arc, et prennent les couleurs dans `sprites-ia/`. Ensuite : `integrer_da.py`, `decouper_sprites.py`, puis toutes les scènes et tous les gestes où elle paraît |
| `outils/etranger/` | L'étranger (X) validé le 22/12/2026 : `etranger.py` (trois poses, avec et sans capuche). Puis relancer `decouper_sprites.py` |
| `outils/machefer/` | Mâchefer, l'ours d'Ormond, validé le 23/12/2026 : `machefer.py` (pose assise, méthode réutilisable pour une bête) et `poses.py` (dressé, en marche, endormi, pièces ; demande scipy), `gardien.py` (forme évoluée : crête de roche, plaque, runes, aura). Puis relancer `decouper_sprites.py` |
| `outils/mere-elodie/` | Christine, la mère d'Elodie, validée le 23/12/2026 : `mere_elodie.py` (version de base et pièces), `guerre.py` (tenue de guerre de soldate du peuple, masse à deux mains, pièces). Puis relancer `decouper_sprites.py` |
| `outils/pere-elodie/` | Le père d'Elodie, portrait provisoire du prologue (`pere_elodie.py`), pas encore validé par Théo |
| `outils/villageois/` | Aubergiste, scieur, marchand de peaux et lavandière du prologue (`villageois.py`, méthode de Gérard), pas encore validés par Théo |
| `outils/eris/` | Eris, gardienne du Phare des Brumes, validée le 23/12/2026 : `eris.py` (sprite 64×64 en couches, ancre, pièces, attente 4 images). Puis relancer `decouper_sprites.py` |
| `outils/gerard/` | Gérard, vieux marin du Phare des Brumes, validé le 23/12/2026 : `gerard.py` (même méthode qu'Eris : couches, cloche, maillet, pièces, attente). Puis relancer `decouper_sprites.py` |
| `outils/cerf/`, `outils/faille/` | Chapitre 1 de l'aventure : le Bosquet et le grand cerf (`cerf/`), le camp, la nuit, la faille et le carrefour (`faille/`) : décors, gestes, scènes animées (demande scipy) ; `faille/souffle.py` : le vent des sept décors de jour (Théo, 29/12/2026), l'herbe noire ne bouge pas |
| `outils/clem/`, `perrin/`, `sporien/`, `sanglier/`, `crete/`, `gue/`, `duel/`, `fort/`, `rive/` | Chapitre 2 de l'aventure : personnages (`clem.py`, `perrin.py`, `sporien.py` : le Chapelin, `sanglier.py`), décors et scènes animées de chaque lieu (demande scipy). Mains de Lisa validées par Théo : `sanglier/mains_lisa.png`, ne pas les refaire |
| `outils/sons/` | `bibliotheque_libre.py` (87 vrais enregistrements CC0, L1 à L87, pas dans le site tant que Théo n'a pas choisi), `sons.py` (sons du pack Kenney RPG Audio, CC0, et sons calculés), `chapitre_2.py` (sons partagés par Théo, Pixabay : jamais les fichiers bruts dans le dépôt) et `musique.py` (six morceaux de Lulle Music, CC BY 4.0)  ; `cendre.py` (la cendre de Lisa, calculée); `ambiances.py` (ruisseau, pluie, petits sons au hasard, et vraies feuilles enregistrées, `sources/`) : gardés par Théo le 29/12/2026, pluie et tonnerre sans scène pour l'instant |
| `outils/aventure/controle_pas.js` | Mesure le glissement des pieds. L'image de marche suit la distance parcourue (`RECIT.foulees` dans `gestes.js`) : toute nouvelle planche de marche y donne sa foulée en pixels |
| `outils/combat/` | Scènes de combat animées : `GUIDE-COMBAT.md` (**à lire avant toute scène animée**), `scene.py` (moteur : poses tenues, arrêts, caméra, effets), `tobie_combat.py` (Tobie articulé), `cour.py` (décor), `essai_duel.py` (duel d'essai, hors histoire), `essai_impact.py` (trois sortes d'impact frames sur le même coup, compte les éclairs), `elodie_combat.py` (Elodie articulée), `clairiere.py` (décor de forêt), `elodie_bois.py` (Elodie fend la bûche), `crepuscule.py` (clairière au soleil couchant), `regards.py` (gros plan sur les yeux), `duel_crepuscule.py` (duel de Tobie et Elodie : auras, boule de feu, voix hors champ) |
| `outils/entrainement/` | Scène animée « L'entraînement » de Tobie et Samson (hors histoire, refonte sonore du duel d'essai, avis de Théo attendu, pas sur la plateforme) : `cour_armes.py` (cour d'armes d'Ardance éclairée à chaque image), `acteurs_cour.py` (attitudes, contacts calculés), `partition.py` (instants), `entrainement.py` (effets, deux tailles de plan, rendu ; demande scipy et ffmpeg), `bruits.py` (bande sonore ; demande la bibliothèque de sons de Théo, jamais dans le dépôt) |
| `outils/loup/` | Image fixe « Elodie et Lisa contre le grand loup brun » (validée le 23/12/2026) : `pinceau.py` (masses, contours), `loup.py`, `heroines.py` (sprites validés de forme 2, seuls bras et arc bandé redessinés), `scene_loup.py` (décor et assemblage, écrit tout ; demande scipy). Scène animée « L'attaque du loup » (en ligne, forêt de Combe-aux-Hêtres) : `loup_profil.py` (loup articulé de profil), `acteurs.py` (poses au sol d'Elodie, course et tir de Lisa), `attaque_loup.py` (partition, effets, rendu). Ses deux suites dans l'aventure, selon le choix du joueur (27/12/2026) : `choix_loup.py combat` ou `poids` (la gravité écrase le loup, Elodie s'évanouit, réveil) |
| `outils/sacrifice/` | Scène animée « Et si… Lisa contre Samson » (hors histoire officielle, validée et mise en ligne le 26/12/2026, Clairière Grise) : `partition.py` (instants, places, rôles), `duel.py` (le duel en trois temps : chocs, flèches, vagues), `troupe.py` (Samson, Lisa formes 3 et 4, Elodie forme 3 articulés), `ours.py` (Mâchefer au galop), `decor.py` (clairière grise, avant et après l'explosion), `sacrifice.py` (effets, bulles, rendu en MP4 ; demande scipy et ffmpeg) |
| `outils/carte/` | Carte en ligne : v6 « Les Deux Rives » (continent trois fois plus large, Mer Close, Cités Franches ; Théo, 29/12/2026). Géographie dans `varennes_v6.py`, dessin dans `carte_v6.py`. Ancienne carte v5 : `carte_v5.py` ; images et décor dans `pieces/nos-sprites/carte/` |
| `planches/` | Planches de design (HTML) montrées à Théo pour valider un style |
| `pieces/` | Bibliothèque de pièces de pixel art (visages, mèches, mains, bottes, plaques) : `catalogue.json` = source, `png/` généré par `outils/pieces/generer.py`, `index.html` = page pour la parcourir. `externes/` = 4 470 pièces libres (personnages, décors, bateaux, architecture antique, animaux, objets, créatures, effets, fonds, décors en couches, portraits, animations de profil jouées sur la page) importées par `outils/pieces/importer_externes.py`, `importer_decors.py`, `importer_opengameart.py`, `importer_animes.py` et `importer_couches.py`, auteurs dans `CREDITS.md` (CC-BY / OGA-BY utilisés = écran « Crédits » obligatoire). `nos-sprites/` = pièces découpées dans Tobie (généré par Théo), Lisa et Elodie par `outils/pieces/decouper_sprites.py` |

Dans la plateforme comme dans le jeu, les scripts sont chargés dans l'ordre de leur `index.html` et partagent les mêmes
variables globales (plateforme : `ATLAS`, `SCENES`, `LIVRES`… ; jeu : `S` = sauvegarde, `B` = combat en cours, `SPECIES`, `MON`, `XD`…).
Un nouveau fichier JS doit y être ajouté au bon endroit.
Pas d'outil de build : on ouvre `index.html` et ça marche (même en double-cliquant le fichier). Garder le site sans dépendance.

## Règles du jeu (archive)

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

**Nouvelle direction artistique (décidée par Théo le 14-15/12/2026)** : sprites de combat 64×64, environ 2,5 à 3 têtes,
visage minuscule sans bouche, une couleur dominante par personnage + or en accent, contours colorés par matière,
poses penchées vers l'avant. Règles chiffrées : `outils/sprites-ia/GUIDE-STYLE.md` ; contrôle : `verif_style.py`.
Références validées : Lisa et Elodie (4 formes chacune), Ormond (base + évolué).

- Héros et alliés tournés vers la droite, ennemis vers la gauche.
- En combat, les sprites 64×64 s'affichent ×1 (64 px) ; dans les dialogues ×2 (128 px).
- Chaque forme d'évolution garde la silhouette et le visage et ajoute une couche (cape, or, coiffe, puis aura).
- Animations : table `ANIM` (donnees.js) ; attente 4 images × 0,2 s, attaque ~12 images avec impact tenu.
  Les unités de la nouvelle DA sont listées dans `HD` (donnees.js).
- Scènes animées et combats : suivre `outils/combat/GUIDE-COMBAT.md` et y reporter les retours de Théo.
- Ajouter un sprite validé : déposer le PNG dans `outils/sprites-ia/`, l'ajouter à `integrer_da.py`, relancer le script.
- Nouveau personnage : lire d'abord `GUIDE-STYLE.md` sections 11 à 14 (sprites que Théo apprécie, coiffures, ordre de travail, traits et matières, clarté et créatures), puis comparer avec `planche_controle.py`.
- Nouvelle arme : lire `outils/armes/GUIDE-ARMES.md`. Nouveau lieu : lire `outils/village/GUIDE-LIEUX.md`. Y reporter les retours de Théo.
- Ne jamais copier le visuel d'un jeu existant : s'inspirer du genre seulement.
- Transition en cours : les bêtes et les 5 autres apprentis sont encore dans l'ancien style C (chibi 32×32).

## Lore

Le lore (continent Varennes, royaume d'Erigne, fiches personnages) vit dans le Google Drive de Théo, dossier « Jeu ».
Le dépôt est public : n'y mettre que ce que la plateforme montre (pas de secrets d'intrigue ni de lieux cachés). Ton : conte lumineux qui s'assombrit.

## Façon de travailler

- Une branche et une pull request par changement ; Théo valide avant fusion dans `main`.
- `main` est publié automatiquement sur GitHub Pages (plateforme à la racine, jeu sous `/jeu/`).
- Si une sauvegarde du jeu change de format, changer la clé `KEY` dans `jeu/js/sauvegarde.js` (les anciennes parties repartent à zéro).
