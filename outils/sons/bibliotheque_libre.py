"""Bibliothèque de vrais enregistrements libres (veille du 29/12/2026). Tous CC0 : utilisables, modifiables et publiables sans condition.
Le dépôt garde la recette et les auteurs (`sources/libres.json`), pas les sons : ils pèsent plusieurs dizaines de Mo et n'entrent dans le site qu'une fois choisis par Théo.

Usage : python3 -I outils/sons/bibliotheque_libre.py CLONES SORTIE
CLONES : dossier où ranger les copies des dépôts (clonés sans leurs fichiers, puis chaque son demandé un par un).
SORTIE : L1.mp3, L2.mp3… et sources/libres.json. Demande numpy et ffmpeg.

Deux origines : `ogaN` = copies GitHub des packs CC0 d'OpenGameArt (zuujis-cc0/opengameart-sound-effect[-N]) ; `s` = extraits de Freesound déjà coupés (kennyzhu2013/myNoise, auteurs dans lib/audio/stems.ts)."""
import json, os, re, subprocess, sys
import numpy as np
T = 44100
# famille, nom, usage proposé, dépôt, fichiers (un motif « a|b » = plusieurs prises mises bout à bout), début en s, durée en s
M8 = 'medieval-sound-effects-weapon-textures/medieval_sfx_textures_1_of_2/'; SW = 'swamp-environment-audio/swamp_sounds/'; WS = '68-workshop-sounds/workshop/workshop/workshop - '
# Écarté : la pluie sur un toit de Freesound 788147 (circulation et sirène d'ambulance derrière).
SONS = [
 ('Vent et feuillages', 'Vent dans les feuilles', 'Sous les hêtres, en lit très bas', 's', 'leaves-wind', 0, 30),
 ('Vent et feuillages', 'Vent dans une forêt', 'Grande forêt, avant la pluie', 's', 'wind-trees', 0, 30),
 ('Vent et feuillages', 'Forêt presque silencieuse', 'Un sous-bois calme', 's', 'forest-quiet', 0, 30),
 ('Vent et feuillages', 'Rafales dans l’herbe', 'Les alpages, la montée', 's', 'grass-wind', 0, 30),
 ('Vent et feuillages', 'Vent dans les hautes herbes sèches', 'Une plaine à la fin de l’été', 's', 'wind-grass', 0, 30),
 ('Vent et feuillages', 'Vent froid', 'Champirault l’hiver, le col', 's', 'wind-field', 0, 30),
 ('Vent et feuillages', 'Rafales basses', 'Un désert, un canyon', 's', 'wind-low', 0, 30),
 ('Vent et feuillages', 'Vent qui siffle dans une fenêtre', 'Une tour, une maison abandonnée', 's', 'wind-gap', 0, 30),
 ('Vent et feuillages', 'Branches sèches dans le vent', 'Un arbre mort, la lisière', 's', 'wind-twigs', 0, 30),
 ('Vent et feuillages', 'Tempête dehors', 'Entendue depuis une maison', 'oga8', 'storm-arwen-2022/storm_arwen_2022.flac', 20, 30),
 ('Vent et feuillages', 'Feuilles mortes remuées', 'Quelqu’un bouge dans un buisson', 'oga12', '|'.join(f'20-rustles-dry-leaves/qubodup-rustle/rustle/rustle0{i}.flac' for i in (1, 2, 5, 6)), 0, 14),
 ('Vent et feuillages', 'Arbre qui craque', 'Un seul craquement, au loin', 'oga9', 'tree-creaking/tree_creak_0.ogg', 0, 12),
 ('Eau douce', 'Ruisseau tout près', 'Le lavoir, le gué', 's', 'creek-close', 0, 30),
 ('Eau douce', 'Filet d’eau en forêt', 'Une source', 's', 'creek-trickle', 0, 30),
 ('Eau douce', 'Ruisseau au loin', 'Fond de vallée', 's', 'brook-far', 0, 30),
 ('Eau douce', 'Rivière', 'Une traversée', 's', 'river', 0, 30),
 ('Eau douce', 'Grande cascade', 'Vue de loin', 's', 'fall-roar', 0, 30),
 ('Eau douce', 'Petite cascade', 'Vue de près', 's', 'fall-sheet', 0, 30),
 ('Eau douce', 'Gouttes isolées', 'Une grotte, un puits', 's', 'dew-1|dew-2|dew-3|drip-1|drip-2|drip-4', 0, 14),
 ('Eau douce', 'Éclaboussures', 'Un pas dans l’eau, une pierre jetée', 'oga12', '|'.join(f'6-short-water-splashes/ezwa-water_splash/ezwa-water_splash/water_splash-0{i}.flac' for i in range(1, 7)), 0, 14),
 ('Eau douce', 'Marais', 'Un marécage vivant', 'oga12', 'swamp-environment-audio/swamp.ogg', 5, 30),
 ('Eau douce', 'Bulles de marais', 'Une vase qui bouillonne', 'oga12', '|'.join(SW + f'bubbling_{i}.ogg' for i in range(1, 5)), 0, 16),
 ('Pluie et orage', 'Pluie sur les feuilles', 'Sous les arbres', 's', 'rain-leaves', 0, 30),
 ('Pluie et orage', 'Averse', 'Dehors, sans abri', 's', 'rainfall', 0, 30),
 ('Pluie et orage', 'Vent mouillé', 'Pluie fine dans l’herbe', 's', 'night-wetwind', 0, 30),
 ('Pluie et orage', 'Tonnerre au loin', 'Trois roulements différents', 's', 'far-thunder-1|far-thunder-2|far-thunder-3', 0, 40),
 ('Pluie et orage', 'Tonnerre tout près', 'Quatre coups différents', 's', 'near-thunder-1|near-thunder-2|near-thunder-3|near-thunder-4', 0, 40),
 ('Mer', 'Mer calme', 'Le Phare des Brumes', 's', 'ocean-calm', 0, 30),
 ('Mer', 'Vaguelettes sur le rivage', 'Le port, une barque', 's', 'tide-lap', 0, 30),
 ('Mer', 'Vagues sur les galets', 'Une plage de Salvène', 's', 'shingle', 0, 30),
 ('Mer', 'Grondement de la mer au loin', 'Depuis la falaise', 's', 'ocean-far', 0, 30),
 ('Mer', 'Mouettes', 'Cinq cris séparés', 's', 'gull-single|gull-ring|gull-cry-a|gull-cry-b|gull-cry-c', 0, 25),
 ('Jour et oiseaux', 'Matin aux oiseaux', 'L’aube au village', 'oga9', 'amb-morning-sounds-perfect-loop/amb_morning_0.ogg', 5, 30),
 ('Jour et oiseaux', 'Forêt avec oiseaux', 'Combe-aux-Hêtres au printemps', 's', 'forest-bed', 0, 30),
 ('Jour et oiseaux', 'Oiseaux proches', 'Un verger, un jardin', 'oga10', 'ambient-bird-sounds/birds-isaiah658_0.ogg', 0, 30),
 ('Jour et oiseaux', 'Petits cris d’oiseaux', 'Un à la fois, au hasard', 'oga11', '|'.join(f'forest-bird-sounds/forest_birds/Forest Birds/Forest Birds {i}.wav' for i in range(1, 11)), 0, 20),
 ('Jour et oiseaux', 'Corbeaux', 'Un champ de bataille, un gibet', 'oga11', 'crows-singing/Crows.ogg', 0, 20),
 ('Nuit', 'Grillons', 'Une nuit d’été', 's', 'insects-crickets', 0, 30),
 ('Nuit', 'Nuit calme', 'Presque rien, très bas', 's', 'insects-low', 0, 30),
 ('Nuit', 'Chouette hulotte', 'Trois appels séparés', 's', 'nightbird-1|nightbird-2|nightbird-4', 0, 25),
 ('Nuit', 'Grenouilles', 'Une mare au loin', 's', 'frog-1|frog-2|frog-3|frog-6', 0, 25),
 ('Nuit', 'Cigales', 'Lumen ou Ardance, en plein été', 'oga1', 'cicada-sounds/082526-cicadasounds_0.ogg', 10, 25),
 ('Bêtes', 'Cheval au trot', 'Un messager, une patrouille', 'oga10', 'horse-trotting/Trot.ogg', 0, 20),
 ('Bêtes', 'Mouton', 'La bergerie de Roc-aux-Cerfs', 'oga9', 'sheep-baa/sheep_baa_0.ogg', 0, 8),
 ('Bêtes', 'Âne', 'Un marchand sur la route', 'oga9', 'donkey-bray/donkey_bray_-_starninjas_0.ogg', 0, 10),
 ('Bêtes', 'Chien qui grogne', 'Trois humeurs', 'oga11', '|'.join(f'dog-snarl-grunt-grumble/dog_0/dog/dog-{x}.flac' for x in ('growl', 'grumble', 'snarl')), 0, 12),
 ('Bêtes', 'Ours qui gronde', 'Mâchefer', 'oga9', 'bear-growls/bear/ogg/bear_01.ogg|bear-growls/bear/ogg/bear_02.ogg', 0, 8),
 ('Bêtes', 'Sanglier', 'Le gué', 'oga1', 'boar-0/boar_0.ogg', 0, 6),
 ('Bêtes', 'Chauves-souris', 'Une grotte, la mine', 'oga9', '|'.join(f'bat-screeches/bat/ogg/bat_0{i}.ogg' for i in (1, 2, 3)), 0, 10),
 ('Bêtes', 'Grandes ailes', 'Un hibou messager, une bête ailée', 'oga9', 'large-wings-flap/wings_flap_large/wings_flap_large.ogg', 0, 8),
 ('Bêtes', 'Lapin qui mange', 'Le ranch de Christine', 'oga10', 'rabbit-eating/RabbitEating.wav', 0, 12),
 ('Village et métiers', 'Marteau sur l’enclume', 'La Rue des Forges', 'oga9', 'hammer-on-anvil/forger_0.ogg|blacksmiths-hammer/blacksmithhammer.wav', 0, 10),
 ('Village et métiers', 'Marteau sur le métal, en rythme', 'Un forgeron au travail', 'oga11', WS + 'metal hammering 4.wav', 0, 15),
 ('Village et métiers', 'Marteau sur le bois', 'Un charpentier, un échafaudage', 'oga11', WS + 'wood hammering.wav', 0, 18),
 ('Village et métiers', 'Tailleur de pierre', 'Un chantier', 'oga9', 'stonecutter-sfx/stonecutter_0.ogg', 0, 8),
 ('Village et métiers', 'Arbre abattu', 'La scierie, la forêt', 'oga3', 'tree-chop-fall-thud/chop-tree-fall.ogg', 0, 15),
 ('Village et métiers', 'Coups de pioche', 'La mine de Champirault', 'oga11', 'mining-sample/mining_1.ogg', 0, 15),
 ('Village et métiers', 'Pelle', 'Un champ, une tombe', 'oga9', 'shovel-sound/shovel_0.ogg', 0, 8),
 ('Village et métiers', 'Rouet', 'Une maison, le soir', 'oga9', 'spinning-wheel-0/spinning_0.ogg', 0, 10),
 ('Village et métiers', 'Treuil et chaîne', 'Une herse, un puits, un monte-charge', 'oga11', '|'.join(f'chain-winch-sounds/winch/winch - Marker #{i}.wav' for i in (2, 5, 8)), 0, 16),
 ('Village et métiers', 'Foule qui parle', 'Le marché, la Grande Place', 'oga9', 'crowd-shoutingspeaking-ambience/crowd_shouting_0.ogg', 0, 25),
 ('Portes et objets', 'Portes de bois', 'Six fermetures différentes', 'oga12', '|'.join(f'door-open-door-close-set/qubodup-DoorSet/qubodup-DoorSet/flac/qubodup-DoorClose0{i}.flac' for i in range(1, 7)), 0, 14),
 ('Portes et objets', 'Porte de pierre', 'Un tombeau, une ruine', 'oga8', 'stone-door/stone_door.ogg', 0, 8),
 ('Portes et objets', 'Carte dépliée, repliée', 'Ouvrir la carte de Varennes', 'oga8', 'opening-and-closing-a-map-sounds/snd_use_map.wav|opening-and-closing-a-map-sounds/snd_close_map.wav', 0, 10),
 ('Portes et objets', 'Pages tournées', 'Le cahier d’Elodie', 'oga9', '|'.join(f'10-book-page-flips/book_flips_-_starninjas/book_flip.{i}.ogg' for i in range(1, 7)), 0, 12),
 ('Portes et objets', 'Bourse de pièces', 'Un paiement', 'oga9', 'sack-of-gold/gold_sack.wav', 0, 6),
 ('Portes et objets', 'Étoffe', 'Un manteau, une cape', 'oga9', 'fabric-rustling/rustling.ogg', 0, 15),
 ('Pas', 'Pas dans la neige sèche', 'Champirault', 'oga12', '|'.join(f'4-dry-snow-steps/qubodup-snow_steps_dry_0/qubodup-snow_steps_dry/snow_step_dry-0{i}.flac' for i in range(1, 5)), 0, 8),
 ('Pas', 'Pas dans la neige mouillée', 'Le redoux', 'oga12', '|'.join(f'9-wet-snow-steps/qubodup-wet_snow_steps/qubodup-wet_snow_steps/snow_step_wet-0{i}.flac' for i in range(1, 7)), 0, 12),
 ('Pas', 'Pas sur gravier enneigé', 'La route du col', 'oga12', '|'.join(f'42-snow-and-gravel-footsteps/corsica_s-walking_in_snow/Corsica_S-Walking_in_Snow/Corsica_S-Walking_on_snow_covered_gravel_0{i}.flac' for i in range(1, 7)), 0, 12),
 ('Pas', 'Pas sur la pierre', 'Une ville, une cour', 'oga11', '|'.join(f'fantozzis-footsteps-grasssand-stone/Fantozzi-footsteps/Fantozzi-footsteps/flac/Fantozzi-Stone{x}.flac' for x in ('L1', 'R1', 'L2', 'R2', 'L3', 'R3')), 0, 10),
 ('Pas', 'Pas dans le sable', 'Une plage, le désert', 'oga11', '|'.join(f'fantozzis-footsteps-grasssand-stone/Fantozzi-footsteps/Fantozzi-footsteps/flac/Fantozzi-Sand{x}.flac' for x in ('L1', 'R1', 'L2', 'R2', 'L3', 'R3')), 0, 10),
 ('Pas', 'Feuilles, gravier, boue, bois', 'Quatre sols, dans cet ordre', 'oga11', '|'.join(f'different-steps-on-wood-stone-leaves-gravel-and-mud/[kdd]DifferentSteps_0/{x}.ogg' for x in ('leaves01', 'leaves02', 'gravel', 'mud02', 'wood01')), 0, 10),
 ('Feu', 'Feu de camp', 'Le camp, le soir', 's', 'fire-bed', 0, 30),
 ('Feu', 'Grand brasier', 'Un incendie, une forge', 's', 'fire-heat', 0, 30),
 ('Feu', 'Crépitements séparés', 'À placer au hasard sur un feu', 's', 'fire-crackle-1|fire-crackle-2|fire-crackle-3|fire-crackle-4|fire-pop-1|fire-pop-2|fire-pop-3', 0, 20),
 ('Grotte et roche', 'Souffle de souterrain', 'La mine, une ruine', 'oga11', 'loopable-dungeon-ambience/dungeon_ambient_1_0.ogg', 5, 30),
 ('Grotte et roche', 'Gouttes en boucle', 'Une cave, une grotte', 'oga12', 'dripping-water-loop/atmosbasement.mp3_.flac', 0, 25),
 ('Grotte et roche', 'Éboulement', 'Un plafond qui cède', 'oga9', 'cave-in/cave_in_-_starninjas_0.ogg', 0, 10),
 ('Grotte et roche', 'Rocher qui tombe', 'La gravité d’Elodie', 'oga9', 'moving-boulder/boulder_drop_0.ogg|breaking-rock/rock_break_0.ogg', 0, 8),
 ('Grotte et roche', 'Glace qui casse', 'Un lac gelé', 'oga11', '|'.join(f'ice-breakingshattering/IceShatters_0/IceShatters/{x}.ogg' for x in ('LedasLuzta', 'LedasLuzta2', 'LedasLuzta4', 'LedasLuzta5')), 0, 10),
 ('Arc de Lisa', 'Flèche encochée', 'Lisa prépare son tir', 'oga8', M8 + 'Scythian Recurve Nock Arrow.wav', 0, 8),
 ('Arc de Lisa', 'Arc court bandé', 'La corde se tend', 'oga8', M8 + 'Scythian Recurve Draw.wav', 0, 15),
 ('Arc de Lisa', 'Tir à l’arc court', 'Le lâcher', 'oga8', M8 + 'Scythian Recurve Shoot.wav', 0, 8),
 ('Arc de Lisa', 'Flèche qui passe tout près', 'Vue de la cible', 'oga8', M8 + 'Scythian Recurve Arrow Passby.wav', 0, 8),
 ('Arc de Lisa', 'Tir au grand arc', 'Les archers du fort', 'oga8', M8 + 'English Longbow Shoot.wav', 0, 8),
 ('Gestes', 'Coups dans le vide', 'Six souffles d’arme', 'oga12', '|'.join(f'swishes-sound-pack/swishes/swishes/swish-{i}.wav' for i in (1, 2, 3, 5, 7, 9)), 0, 8),
]


def git(d, *a, **k): return subprocess.run(['git', '-C', d, *a], capture_output=True, check=True, **k).stdout


def cloner(base, r):
    d = os.path.join(base, 'mynoise' if r == 's' else r)
    if not os.path.isdir(d):
        n = r[3:] if r != 's' else ''; u = 'kennyzhu2013/myNoise' if r == 's' else 'zuujis-cc0/opengameart-sound-effect' + ('' if n == '1' else '-' + n)
        subprocess.run(['git', 'clone', '-q', '--depth', '1', '--filter=blob:none', '--no-checkout', 'https://github.com/' + u, d], check=True)
    return d


def credits_s(d):
    t = git(d, 'show', 'HEAD:lib/audio/stems.ts').decode(); c = {}
    for b in re.findall(r'\{\s*id:.*?\}', t, re.S):
        g = {k: (re.search(k + r':\s*"([^"]*)"', b) or [0, ''])[1] for k in ('id', 'title', 'author', 'sourceUrl')}; c[g['id']] = (g['title'], g['author'], g['sourceUrl'])
    for i, titre, auteur, n in re.findall(r'call\("([^"]+)", "[^"]+", "([^"]+)", "([^"]+)", "(\d+)"\)', t): c[i] = (titre, auteur, f'https://freesound.org/s/{n}/')
    return c


def credits_oga(d):
    t = git(d, 'show', 'HEAD:README.md').decode()
    vrai = {'MedicineStorm': 'Ben Jaszczak et Brian Nelson (StillNorthMedia)'}      # MedicineStorm n'a fait que déposer le pack
    return {a: (b, vrai.get(c, c), u) for a, b, c, u in re.findall(r'<b><a href="([^"]+)">([^<]*)</a></b><br><sub>by (.*?) · <a href="([^"]+)"', t)}


def lire(octets):
    x = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'pipe:0', '-ac', '2', '-ar', str(T), '-f', 'f32le', '-'], input=octets, capture_output=True, check=True).stdout; return np.frombuffer(x, 'f4').reshape(-1, 2).astype(float)


def rogner(a, seuil=.012):
    """Enlève le silence du début et de la fin d'une prise."""
    e = np.abs(a).max(1); i = np.flatnonzero(e > seuil * e.max()); return a[max(0, i[0] - 400):i[-1] + 2000] if len(i) else a


def main(base, sortie):
    os.makedirs(sortie, exist_ok=True); fiche, cred = [], {}
    for k, (fam, nom, usage, r, motif, debut, duree) in enumerate(SONS, 1):
        d = cloner(base, r); cred.setdefault(r, credits_s(d) if r == 's' else credits_oga(d)); prises, qui = [], []
        for f in motif.split('|'):
            a = lire(git(d, 'show', 'HEAD:' + (f'public/audio/stems/{f}.mp3' if r == 's' else f))); prises.append(a); c = cred[r][f if r == 's' else f.split('/')[0]]
            if c not in qui: qui.append(c)
        if len(prises) > 1: a = np.concatenate([np.concatenate([(p := rogner(q)) * .6 / max(1e-6, np.abs(p).max()), np.zeros((int(.45 * T), 2))]) for q in prises])
        else: a = rogner(prises[0]) if len(prises[0]) < 20 * T else prises[0]
        if len(a) > (debut + 2) * T: a = a[int(debut * T):]
        coupe = len(a) > duree * T; a = a[:int(duree * T)].copy(); a *= .7 / max(1e-6, np.abs(a).max()); n = len(a)
        if coupe: m = min(n // 4, T); a[-m:] *= np.linspace(1, 0, m)[:, None]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(T), '-i', 'pipe:0', '-b:a', '112k', '-map_metadata', '-1', os.path.join(sortie, f'L{k}.mp3')], input=a.astype('f4').tobytes(), check=True)
        fiche.append(dict(numero=f'L{k}', nom=nom, famille=fam, usage=usage, licence='CC0', sources=[dict(titre=t, auteur=q, page=u) for t, q, u in qui], depot=r, fichiers=motif.split('|'))); print(f'L{k}', nom, round(n / T, 1), 's', '+'.join(q for _, q, _ in qui), flush=True)
    os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources'), exist_ok=True)
    json.dump(fiche, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources', 'libres.json'), 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__': main(*sys.argv[1:])
