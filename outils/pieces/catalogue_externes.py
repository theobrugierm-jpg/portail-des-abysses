"""Écriture commune des pièces externes : catalogue.json (clé « externes ») et pieces/CREDITS.md.

Utilisé par importer_externes.py (personnages, armes) et importer_decors.py (décors, objets, créatures, effets)
importer_opengameart.py (bateaux, antique, désert, animaux), importer_animes.py (animations de profil, effets)
et importer_couches.py (décors en couches, combats à impact frames, portraits).
Un import ne remplace que les pièces de ses propres sources : celles des autres sources sont conservées.
"""
import json, os, shutil

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SORTIE = os.path.join(RACINE, 'pieces', 'externes')
INTERDIT = ('SA', 'GPL', 'NC', 'ND')


def licence_acceptee(licence):
    return bool(licence.strip()) and not any(mot in licence.upper().replace(' ', '-').split('-') for mot in INTERDIT)


def enregistrer(pieces, sources):
    """pieces : dicts avec nom, famille, source, image, licence, auteurs, liens (et « type » si planche ou animation)."""
    chemin = os.path.join(RACINE, 'pieces', 'catalogue.json')
    with open(chemin, encoding='utf-8') as f:
        cat = json.load(f)
    gardees = [p for p in cat.get('externes', []) if p['source'] not in sources]
    noms = {p['nom'] for p in gardees}
    for cle in sources:
        shutil.rmtree(os.path.join(SORTIE, cle), ignore_errors=True)
    nouvelles = []
    for p in pieces:
        if not licence_acceptee(p['licence']):
            raise SystemExit(f"Licence refusée pour {p['nom']} : {p['licence']}")
        if p['nom'] in noms:
            raise SystemExit(f"Nom en double : {p['nom']}")
        noms.add(p['nom'])
        dossier = os.path.join(SORTIE, p['source'], p['famille'])
        os.makedirs(dossier, exist_ok=True)
        p['image'].save(os.path.join(dossier, p['nom'] + '.png'))
        fiche = {'nom': p['nom'], 'famille': p['famille'], 'source': p['source'],
                 'fichier': f"externes/{p['source']}/{p['famille']}/{p['nom']}.png",
                 'largeur': p['image'].width, 'hauteur': p['image'].height,
                 'licence': p['licence'], 'auteurs': p['auteurs'], 'liens': p['liens']}
        for option in ('type', 'planche', 'images', 'case', 'durees', 'ancre', 'boucle'):
            if p.get(option):
                fiche[option] = p[option]
        nouvelles.append(fiche)
    cat['externes'] = gardees + nouvelles
    cat['sources_externes'] = {**cat.get('sources_externes', {}), **sources}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
        f.write('\n')
    ecrire_credits(cat)
    return nouvelles


def ecrire_credits(cat):
    lignes = ['# Crédits des pièces externes', '',
              'Pièces de `pieces/externes/`, importées par `outils/pieces/importer_externes.py`, `importer_decors.py`, `importer_opengameart.py`, `importer_animes.py` et `importer_couches.py`.',
              'Seules des licences qui autorisent la redistribution et la modification sont acceptées :',
              'CC0 (aucune obligation), CC-BY et OGA-BY (citer les auteurs). Rien en CC-BY-SA ni GPL.',
              'Modifications faites à l\'import : recadrage, découpe des planches en objets, noms en français. Couleurs d\'origine.',
              '', '**Si une de ces pièces sert sur la plateforme ou dans le jeu, ses auteurs doivent apparaître dans un écran',
              '« Crédits » (obligation des licences CC-BY et OGA-BY).**', '']
    for cle, info in cat['sources_externes'].items():
        liste = [p for p in cat['externes'] if p['source'] == cle]
        lignes += [f"## {info['nom']}", '', f"Source : {info['url']} (version {info.get('version', '?')})", '']
        if all(p['licence'] == 'CC0' for p in liste):
            auteurs = sorted({p['auteurs'] for p in liste})
            liens = sorted({l for p in liste for l in p['liens']})
            lignes += [f"{len(liste)} pièces, toutes en **CC0** (domaine public). Auteurs : {' ; '.join(auteurs)}.", '',
                       'Pages d\'origine : ' + ' · '.join(liens), '']
            continue
        lignes += ['| Pièce | Licence | Auteurs | Lien |', '|---|---|---|---|']
        for p in liste:
            if p.get('planche'):
                continue   # objet découpé : mêmes auteurs que sa planche, déjà listée
            lignes.append(f"| {p['nom']} | {p['licence']} | {p['auteurs']} | {' '.join(p['liens'])} |")
        lignes.append('')
        if any(p.get('planche') for p in liste):
            lignes += ['Les objets découpés portent le nom de leur planche suivi d\'un numéro : mêmes auteurs, même licence.', '']
    lignes += ['Licences : CC0 https://creativecommons.org/publicdomain/zero/1.0/ · CC-BY 3.0 '
               'https://creativecommons.org/licenses/by/3.0/ · CC-BY 4.0 https://creativecommons.org/licenses/by/4.0/ · '
               'OGA-BY https://static.opengameart.org/OGA-BY-3.0.txt', '']
    with open(os.path.join(RACINE, 'pieces', 'CREDITS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lignes))
