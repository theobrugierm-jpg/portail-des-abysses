# Redessine Champirault dans les 4 styles et range scènes + pièces dans pieces/nos-sprites/village/,
# puis met à jour pieces/catalogue.json (source « village »).
# Usage (depuis la racine du dépôt) : python3 outils/village/exporter_bibliotheque.py [POLICES]
import sys, os, json, subprocess, shutil, tempfile
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
RACINE = os.path.abspath(os.path.join(ICI, '..', '..'))
FONTS = sys.argv[1] if len(sys.argv) > 1 else '/tmp/carte'
DEST = os.path.join(RACINE, 'pieces', 'nos-sprites', 'village')
os.makedirs(DEST, exist_ok=True)
import batiments_rpg as B, batiments_bourg as BB
from batiments_rpg import PAL_RPG as R, PAL_DIORAMA as D

entrees = []
def ajoute(nom, famille, usage, fichier_src=None, sp=None):
    chemin = os.path.join(DEST, nom + '.png')
    im = Image.open(fichier_src) if fichier_src else sp.rogne()
    im.save(chemin)
    entrees.append(dict(nom=nom, famille=famille, source='village', forme='decor', fichier='nos-sprites/village/' + nom + '.png',
                        largeur=im.width, hauteur=im.height, usage=usage))

# 1. scènes complètes
tmp = tempfile.mkdtemp()
for script in ['champirault_hiver', 'champirault_hiver_v2', 'champirault_rpg', 'champirault_diorama', 'champirault_bourg']:
    subprocess.run([sys.executable, os.path.join(ICI, script + '.py'), tmp, FONTS], check=True, stdout=subprocess.DEVNULL)
SCENES = [('champirault-v2-sans-noms.png', 'champirault_hiver_v2', 'Style hiver, VERSION RETENUE (v2, 20/12/2026) : plus grand et plus détaillé'),
          ('champirault-v2.png', 'champirault_hiver_v2_noms', 'Version retenue (v2), avec les noms des lieux'),
          ('champirault-sans-noms.png', 'champirault_hiver', 'Style hiver : village enneigé en fin de journée'),
          ('champirault.png', 'champirault_hiver_noms', 'Style hiver, avec les noms des lieux'),
          ('champirault-rpg-sans-noms.png', 'champirault_rpg', 'Style RPG verdoyant : chemins de terre, grands arbres ronds'),
          ('champirault-rpg.png', 'champirault_rpg_noms', 'Style RPG verdoyant, avec les noms'),
          ('champirault-bourg-sans-noms.png', 'champirault_bourg', 'Style bourg serré : vue aérienne lointaine, rues courbes'),
          ('champirault-bourg.png', 'champirault_bourg_noms', 'Style bourg serré, avec les noms'),
          ('champirault-diorama.png', 'champirault_diorama', 'Style diorama : chaque lieu sur son socle de terre')]
for f, nom, usage in SCENES: ajoute(nom, 'village entier', usage, os.path.join(tmp, f))

# 2. style hiver (pièces produites par champirault_hiver.py)
for f in sorted(os.listdir(os.path.join(tmp, 'pieces'))):
    ajoute(f[:-4], 'style hiver v2 (retenu)' if f.startswith('hiver2_') else 'style hiver v1', 'Bâtiment ou décor enneigé (vue de dessus 3/4)', os.path.join(tmp, 'pieces', f))

# 3. styles RPG et diorama (mêmes fonctions, deux palettes)
VERT = ((34, 62, 38), (52, 98, 46), (84, 140, 56), (142, 186, 80))
AUTO = ((92, 40, 28), (156, 72, 36), (206, 120, 52), (236, 176, 90))
JAUNE = ((96, 74, 30), (160, 128, 44), (206, 176, 64), (238, 220, 120))
for pre, P, fam in [('rpg', R, 'style RPG verdoyant'), ('diorama', D, 'style diorama')]:
    L = [('taverne', B.taverne(P), 'Taverne à deux niveaux, enseigne et tonneaux'),
         ('atelier_mage', B.atelier_mage(P), "Atelier de mage avec tour runique (Abel)"),
         ('ecole', B.ecole(P), 'École avec clocheton'),
         ('entree_mine', B.entree_mine(P), 'Entrée de mine boisée, à poser au pied d\'une falaise'),
         ('chevalement', B.chevalement(P), 'Tour de puits de mine avec poulie'),
         ('forge', B.forge(P), 'Forge avec appentis, foyer et enclume'),
         ('scierie', B.scierie(P), 'Scierie, pile de rondins et potence'),
         ('moulin', B.moulin(P), 'Moulin à vent'),
         ('grange', B.grange(P), 'Grange et bottes de foin'),
         ('maison_pignon_tuile', B.maison_pignon(P, w=20, toit='tuile', matiere='torchis', seed=1), 'Maison à pignon, tuiles et torchis'),
         ('maison_pignon_chaume', B.maison_pignon(P, w=18, toit='chaume', matiere='pierre', seed=3), 'Maison à pignon, chaume et pierre'),
         ('maison_pignon_bois', B.maison_pignon(P, w=20, toit='bardeau', matiere='bois', seed=5), 'Maison à pignon en bois'),
         ('maison_longue_tuile', B.maison_longue(P, w=28, toit='tuile', matiere='torchis', chem=1, seed=4), 'Maison longue, tuiles'),
         ('maison_longue_bois', B.maison_longue(P, w=26, toit='bardeau', matiere='bois', chem=1, seed=2), 'Maison longue en bois'),
         ('puits', B.puits(P), 'Puits couvert'), ('mat_fete', B.mat_fete(P), 'Mât de fête à rubans'),
         ('tonneau', B.tonneau(P), 'Tonneau'), ('caisses', B.caisses(P), 'Caisses empilées'),
         ('wagonnet', B.wagonnet(P), 'Wagonnet de minerai runique'), ('minerai_bleu', B.tas_minerai((110, 190, 240), P), 'Tas de minerai runique'),
         ('minerai_fer', B.tas_minerai((200, 90, 50), P), 'Tas de minerai de fer'), ('potager', B.potager(16, 10, P), 'Potager'),
         ('cloture', B.cloture(24, P), 'Clôture de bois'),
         ('arbre_vert', B.arbre_rond(9, VERT, 1, P['ink']), 'Grand arbre rond'), ('arbre_automne', B.arbre_rond(9, AUTO, 2, P['ink']), 'Arbre d\'automne'),
         ('arbre_jaune', B.arbre_rond(8, JAUNE, 3, P['ink']), 'Arbre doré'), ('sapin', B.sapin(15), 'Sapin')]
    for nom, sp, usage in L: ajoute(pre + '_' + nom, fam, usage, sp=sp)

# 4. style bourg serré
L = [('maison_longue', BB.petite_maison(10, 7, 3, 'long', 0, 1), 'Petite maison vue de loin (faîte horizontal)'),
     ('maison_pignon', BB.petite_maison(8, 8, 3, 'pignon', 2, 2), 'Petite maison vue de loin (pignon)'),
     ('rangee', BB.bloc(4, 3), 'Rangée de maisons accolées'),
     ('taverne', BB.taverne_b(), 'Taverne vue de loin'), ('atelier_mage', BB.atelier_b(), 'Atelier de mage vu de loin'),
     ('ecole', BB.ecole_b(), 'École vue de loin')]
for i, pal in enumerate(BB.ARBRES): L.append(('arbre_%d' % (i + 1), BB.arbre_b(4, pal), 'Arbre de jardin'))
for nom, sp, usage in L: ajoute('bourg_' + nom, 'style bourg serré', usage, sp=sp)
# 5. planche de bâtiments générée par Théo (sprite-ai.art), découpée et harmonisée
ia = os.path.join(tmp, 'ia'); subprocess.run([sys.executable, os.path.join(ICI, 'decouper_planche_ia.py'), ia], check=True)
NOMS_IA = dict(maison_colombage='Maison à colombages, tuiles', auberge='Auberge à toit d\'ardoise et enseigne', maison_auvents='Grande maison avec auvents',
               clocher='Clocher', tour_de_guet='Tour de guet et annexe', grande_auberge='Grande auberge avec aile', maison_de_pierre='Maison blanche à toit de tuiles',
               atelier_potence='Atelier avec potence', lanterne='Poteau de lanterne', maison_blanche='Maison étroite à pignon', etal_marche='Étal de marché')
ajoute('ia_planche_batiments', 'planche IA de Théo', 'Planche d\'origine générée par Théo sur sprite-ai.art (vue isométrique)', os.path.join(ia, 'ia_planche_batiments.png'))
for k, v in NOMS_IA.items():
    ajoute('ia_' + k, 'planche IA de Théo', v + ' (contour d\'encre ajouté)', os.path.join(ia, 'ia_' + k + '.png'))
    ajoute('ia_' + k + '_neige', 'planche IA de Théo', v + ', sous la neige', os.path.join(ia, 'ia_' + k + '_neige.png'))
shutil.rmtree(tmp)

# 6. catalogue
cat_p = os.path.join(RACINE, 'pieces', 'catalogue.json')
cat = json.load(open(cat_p, encoding='utf-8'))
cat['nos_sprites'] = [p for p in cat['nos_sprites'] if p.get('source') != 'village'] + entrees
cat['sources_nos_sprites']['village'] = dict(nom='Village de Champirault (4 styles)',
    note="Dessiné par script (outils/village/), inspiré des modèles de Théo sans en copier les images : hiver, RPG verdoyant, diorama, bourg serré. Scènes entières puis bâtiments et décors réutilisables. Plus la planche de bâtiments générée par Théo sur sprite-ai.art (compte gratuit : un usage commercial demanderait l'offre payante), découpée avec notre contour et une version enneigée.")
json.dump(cat, open(cat_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(entrees), 'pièces')
