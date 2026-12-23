"""Range l'essai « Elodie grand format » dans la bibliothèque : sprites entiers et pièces, chacune dessinée seule et complète.
Usage (depuis la racine du dépôt) : python3 outils/grand-format/exporter_bibliotheque.py"""
import json, os, sys
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(os.path.dirname(ICI)); sys.path.insert(0, ICI)
from elodie import elodie

SOURCE = 'elodie_grand'
ENTIERS = {
    'retenue': ('complet', 'Elodie en grand format, dernière version : dos droit, cheveux noirs aux épaules, main posée sur la hache'),
    'cheveux-longs': ('cheveux_longs_complet', 'Variante aux longues couettes ondulées, bras plus écartés'),
    'hache-epaule': ('hache_epaule_complet', 'Premier essai trapu (107 px) : hache sur l\'épaule, main sur la hanche'),
}
PIECES = [
    ('chevelure', 'cheveux', 'Cheveux noirs à raie de côté, frange balayée, deux couettes courtes', 'nuque meches_vent calotte meche_front meche_tempe_g meche_tempe_d couette_loin ruban_loin couette_pres ruban_pres'),
    ('visage', 'visage', 'Visage neutre de trois quarts, grands yeux bruns, cou', 'cou visage'),
    ('chale', 'tissus', 'Châle court noué, broche d\'or', 'chale broche'),
    ('pan_chale', 'tissus', 'Pan de châle emporté par le vent', 'pan_chale'),
    ('corsage', 'tissus', 'Corsage de cuir lacé sur chemise de lin', 'chemise corsage'),
    ('ceinture', 'accessoires', 'Ceinture de cuir à boucle d\'or, bourse', 'ceinture boucle lien_sac bourse'),
    ('jupe', 'tissus', 'Longue jupe relevée d\'un côté, galon d\'or', 'jupe galon'),
    ('jupon', 'tissus', 'Jupon de lin plissé', 'jupon'),
    ('bras_repos', 'mains', 'Bras au repos : manche de lin, poignet de cuir, main aux doigts repliés', 'avantbras_pres brassard_pres main_pres manche_pres'),
    ('bras_appui', 'mains', 'Bras en appui, main posée sur un manche', 'avantbras_loin brassard_loin main_loin manche_loin'),
    ('main_repos', 'mains', 'Main au repos, doigt par doigt', 'main_pres'),
    ('main_appui', 'mains', 'Main posée, pouce détaché', 'main_loin'),
    ('bottines', 'pieds', 'Bottines hautes à lacets', 'botte_loin botte_pres'),
    ('hache', 'armes', 'Grande hache de bûcheronne debout, bague d\'or', 'manche pommeau fer bague'),
]


def main():
    noms = {n for n, _ in elodie().pieces}
    dossier = os.path.join(RACINE, 'pieces', 'nos-sprites', SOURCE); os.makedirs(dossier, exist_ok=True)
    liste = []

    def ajoute(nom, fam, usage, forme, im):
        im = im.crop(im.getbbox()); im.save(os.path.join(dossier, nom + '.png'))
        liste.append({'nom': nom, 'famille': fam, 'source': SOURCE, 'forme': forme, 'fichier': f'nos-sprites/{SOURCE}/{nom}.png',
                      'largeur': im.width, 'hauteur': im.height, 'usage': usage})

    for f, (nom, usage) in ENTIERS.items():
        ajoute('elodie_grand_' + nom, 'personnages', usage, 'essai', Image.open(os.path.join(RACINE, 'outils', 'sprites-ia', 'elodie-grand-format', f'elodie-{f}.png')))
    for nom, fam, usage, parts in PIECES:
        parts = set(parts.split()); assert parts <= noms, parts - noms
        ajoute('elodie_grand_' + nom, fam, usage, 'pièce', elodie(parts).rendu())
    chemin = os.path.join(RACINE, 'pieces', 'catalogue.json'); cat = json.load(open(chemin, encoding='utf-8'))
    cat['nos_sprites'] = [q for q in cat['nos_sprites'] if q['source'] != SOURCE] + liste
    cat['sources_nos_sprites'][SOURCE] = {'nom': 'Elodie en grand format (essai du 23/12/2026)',
        'note': 'Dessiné par Claude (outils/grand-format/), 175 px de haut. Essai non poursuivi, gardé par Théo comme source d\'inspiration : ce n\'est pas l\'apparence officielle d\'Elodie.'}
    json.dump(cat, open(chemin, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(liste), 'éléments écrits dans', os.path.relpath(dossier, RACINE))


if __name__ == '__main__':
    main()
