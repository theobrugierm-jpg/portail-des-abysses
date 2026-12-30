# Labo des sprites

Page privée où Théo regarde, compare et retouche les sprites, et colle ceux dont il veut que Claude s'inspire.
Elle n'est pas sur le site public : elle contient des références dont l'auteur est inconnu.

- `construire.py <sortie> [dossier jeu-gacha privé]` rassemble les images et copie `page/` ; publier ensuite tout le dossier de sortie.
- Sprites pas encore publiés : les ajouter dans `labo/en-cours.json` du dossier privé, jamais dans le dépôt (secrets d'intrigue).
- `anciens-sprites.json` : bêtes d'Erigne et six apprentis dans l'ancien style 32×32 (grilles et palettes), récupérés de l'ancien jeu. Seule image existante de Théo le pêcheur, Léna et Elise.
- `page/js/` : `outils.js` (pixels, couleurs), `donnees.js` (images et mémoire), `galerie.js` (vitrine, recherche, comparaison),
  `atelier.js` (dessin, sélection, calques), `panneaux.js` (couleurs, calques, étude), `coller.js` (capture → vrais pixels), `app.js`.
- Mémoire du labo : `versions` (retouches et pièces ; `statut: pret` = Théo attend une reprise, `repris` = c'est dans le jeu),
  `colles` (sprites collés, `origine` : inconnu, libre ou moi), `avis` (coups de cœur et notes), `morceaux` (grosses images coupées).
- Reprendre une retouche : lire `versions`, remettre les calques à plat, écrire le résultat dans `fichier` (agrandi de `ech` s'il existe).
  Si un script de `outils/` fabrique ce sprite, y reporter la retouche, sinon elle sera perdue au prochain lancement.
- Un sprite collé d'origine inconnue sert d'inspiration : aucun de ses pixels dans le dépôt ni dans le jeu.
- Ne jamais changer l'`id` d'une image déjà publiée : les retouches et les coups de cœur s'y rattachent.
