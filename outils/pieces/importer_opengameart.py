"""Importe la deuxième vague d'assets libres, depuis https://opengameart.org, dans pieces/externes/.

Usage (depuis la racine du dépôt) :
  python3 outils/pieces/importer_opengameart.py <dossier de téléchargement>
Les fichiers absents du dossier sont téléchargés, puis les zips sont ouverts (images et plans Tiled seulement).

Quand une page propose plusieurs licences, on retient OGA-BY ou CC-BY, jamais SA ni GPL.
Volontairement laissés de côté :
  - la planche principale d'« Ancient Roman Architecture » (elle reprend des murs d'un autre auteur sous CC-BY-SA) ;
  - « Mage City Arcanos » (conversion d'un jeu de tuiles RPG Maker) ;
  - les 200 portraits Lorestrome (peinture numérique, pas du pixel art) ;
  - les images « preview » des packs LPC (décors d'autres auteurs) : bateaux et temples sont remontés d'après les plans
    Tiled, sans ces décors.
"""
import base64, os, re, struct, sys, urllib.parse, urllib.request, zipfile, zlib
from PIL import Image
from catalogue_externes import enregistrer
from importer_decors import bande, lire, objets, rogner

OGA = 'https://opengameart.org/'
SOURCES = {
    'oga_lieux': {'nom': 'OpenGameArt, bateaux, architecture antique et désert', 'url': OGA, 'version': 'fichiers du 22/12/2026',
                  'note': 'Grille de 32 px, vue de dessus 3/4 : Salvène, Lumen, Ardance et les ruines.'},
    'oga_animaux': {'nom': 'OpenGameArt, animaux', 'url': OGA, 'version': 'fichiers du 22/12/2026',
                    'note': 'Chevaux, chiens, chats, oiseaux et bêtes sauvages. Les bandes se lisent de gauche à droite.'},
    'oga_tuiles': {'nom': 'OpenGameArt, village et nature', 'url': OGA, 'version': 'fichiers du 22/12/2026',
                   'note': 'Slates (Ivan Voirol) et Hyptosis : moulins, rails de mine, enseignes, arbres, ruines.'},
}

# clé -> (page, licence retenue, auteurs, fichiers à télécharger)
B16 = 'bluecarrot16'
PACKS = {
    'bateau': ('lpc-ship', 'OGA-BY 3.0', f'{B16}, commande de Sander Frenken', ['lpc-ship.zip']),
    'chevaux': ('lpc-horses', 'OGA-BY 3.0', B16, [f'horse-{c}_0.png' for c in ('black', 'brown', 'golden', 'gray', 'white')]),
    'grec': ('lpc-compatible-ancient-greek-architecture', 'OGA-BY 3.0', 'Wolthera van Hövell tot Westerflier (TheraHedwig)',
             ['LPC_Ancient_Greece_Architecture.png']),
    'romain': ('lpc-compatible-ancient-roman-architecture', 'OGA-BY 3.0', 'Wolthera van Hövell tot Westerflier (TheraHedwig)',
               ['LPC_compatible_Ancient_Roman_Architecture.zip']),
    'adobe': ('lpc-adobe-town-set', 'OGA-BY 3.0', f'{B16}, d\'après Sharm (Lanea Zimmerman) et William Thompson', ['adobe-2.png']),
    'adobe_maison': ('lpc-adobe-building-set', 'OGA-BY 3.0', 'Sharm (Lanea Zimmerman), contribution de William Thompson', ['adobe building set.zip']),
    'arabe': ('lpc-arabic-elements', 'OGA-BY 3.0', 'Sharm (Lanea Zimmerman), contribution de William Thompson', ['arabic set.zip']),
    'desert': ('lpc-desert-ruins', 'OGA-BY 3.0', f'{B16}, commande de Pierre Vigier', ['lpc-desert-ruins.zip']),
    'jungle': ('lpc-jungle-ruins', 'OGA-BY 3.0', f'{B16}, commande de Pierre Vigier', ['lpc-jungle-ruins.zip']),
    'siege': ('lpc-siege-weapons', 'OGA-BY 3.0', f'{B16}, commande de castelonia',
              ['catapult_1.png', 'catapult-upgrade.png', 'ballista.png', 'ballista-upgrade.png', 'ballista-arm.png', 'cannon_4.png',
               'cannon-wheels-fg.png', 'wheels-bg.png', 'wheels-bg-upgrade.png', 'wheels-fg.png', 'wheels-fg-upgrade.png']),
    'chats_chiens': ('lpc-cats-and-dogs', 'OGA-BY 3.0', B16, ['cat_0.png', 'dog_2.png']),
    'oiseaux': ('lpc-birds', 'OGA-BY 3.0', f'{B16}, commande de castelonia',
                [f'bird_{x}.png' for x in ('1_bluejay', '1_brown', '1_red', '1_white', '1_white_crest', '2_black', '2_blue', '2_brown_1',
                                           '2_brown_2', '2_cardinal', '2_eagle', '2_red', '2_white', '3_robin_0', '3_sparrow')]),
    'betes': ('lpc-bears-deer-lions-and-more', 'CC-BY 4.0', 'tapatilorenzo', ['lpc_animals_2022_v1.1.zip']),
    'profil': ('animated-wild-animals', 'CC0', 'ScratchIO', ['All.zip']),
    'hiver': ('winter-birds', 'CC0', 'Refuzzle', ['Winter Birds_1.png']),
    'slates': ('slates-32x32px-orthogonal-tileset-by-ivan-voirol', 'CC-BY 4.0', 'Ivan Voirol',
               ['Slates v.2 [32x32px orthogonal tileset by Ivan Voirol]_1.png']),
    'hyptosis': ('lots-of-free-2d-tiles-and-sprites-by-hyptosis', 'CC-BY 3.0', 'Hyptosis (déposé par Zabin)',
                 ['hyptosis_til-art-batch-2.png', 'hyptosis_tile-art-batch-3_0.png']),
}


def telecharger(dossier):
    for cle, (page, _, _, fichiers) in PACKS.items():
        ici = os.path.join(dossier, page)
        os.makedirs(ici, exist_ok=True)
        for f in fichiers:
            chemin = os.path.join(ici, f)
            if not os.path.exists(chemin):
                url = OGA + 'sites/default/files/' + urllib.parse.quote(f)
                with urllib.request.urlopen(url, timeout=90) as r:
                    contenu = r.read()
                with open(chemin, 'wb') as s:
                    s.write(contenu)
            if f.endswith('.zip'):
                with zipfile.ZipFile(chemin) as z:
                    for n in z.namelist():
                        nom = os.path.basename(n)
                        if nom.endswith(('.png', '.tmx')) and not nom.startswith('.') and 'MACOSX' not in n:
                            with open(os.path.join(ici, nom), 'wb') as s:   # nom seul : rien ne peut sortir du dossier
                                s.write(z.read(n))


def effacer(im, efface):
    """Rend transparents les pixels dont la couleur vérifie efface(r, v, b)."""
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            if px[x, y][3] and efface(*px[x, y][:3]):
                px[x, y] = (0, 0, 0, 0)
    return im


def principal_objet(im):
    """Le plus grand morceau d'une zone, sans les bouts de tuiles voisines."""
    return max(objets(im), key=lambda m: m.width * m.height)


class Lot:
    """Fabrique les fiches d'un pack : planche entière, zones découpées à la main, objets, animations."""
    def __init__(self, dossier, cle, source):
        page, self.licence, self.auteurs, _ = PACKS[cle]
        self.dossier, self.lien, self.source = os.path.join(dossier, page), OGA + 'content/' + page, source

    def image(self, fichier):
        return lire(os.path.join(self.dossier, fichier))

    def fiche(self, nom, famille, im, **plus):
        return {'nom': nom, 'famille': famille, 'source': self.source, 'image': im, 'licence': self.licence,
                'auteurs': self.auteurs, 'liens': [self.lien], **plus}

    def planche(self, nom, famille, im):
        return self.fiche(nom, famille, rogner(im), type='planche')

    def zones(self, im, prefixe, famille, table, planche=None, extraire=rogner):
        for nom, (x, y, l, h) in table.items():
            yield self.fiche(prefixe + nom, famille, extraire(im.crop((x, y, x + l, y + h))), planche=planche)

    def serie(self, morceaux, nom, famille, planche=None):
        for i, m in enumerate(morceaux, 1):
            yield self.fiche(f'{nom}_{i:02d}', famille, m, planche=planche)

    def rangee(self, im, nom, famille, ligne, l, h, n, depart=0, planche=None):
        images = [im.crop((c * l, ligne * h, (c + 1) * l, (ligne + 1) * h)) for c in range(depart, depart + n)]
        return self.fiche(nom, famille, bande(images), type='animation', planche=planche)


def assembler(chemin, ignorer=lambda image, x, y: False):
    """Remonte un plan Tiled (.tmx) tuile par tuile, sans les images « preview » ni les terrains d'autres auteurs."""
    with open(chemin, encoding='utf-8') as f:
        s = f.read()
    l, h = map(int, re.search(r'<map [^>]*? width="(\d+)" height="(\d+)"', s).groups())
    jeux = []
    for premier, reste in re.findall(r'<tileset firstgid="(\d+)"(.*?)(?=<tileset|<layer)', s, re.S):
        source, cote = re.search(r'image source="([^"]+)"', reste), re.search(r'tilewidth="(\d+)"', reste)
        garde = source and 'preview' not in source[1]
        im = lire(os.path.join(os.path.dirname(chemin), os.path.basename(source[1]))) if garde else None
        jeux.append((int(premier), im, int(cote[1]) if cote else 32, source and source[1]))
    jeux.sort(key=lambda j: -j[0])
    sortie = Image.new('RGBA', (l * 32, h * 32))
    for donnees in re.findall(r'<data[^>]*>\s*([^<]+?)\s*</data>', s):
        for k, v in enumerate(struct.unpack(f'<{l * h}I', zlib.decompress(base64.b64decode(donnees)))):
            miroir, v = v >> 29, v & 0x1fffffff
            if not v:
                continue
            premier, im, cote, source = next(j for j in jeux if j[0] <= v)
            if im is None:
                continue
            n, colonnes = v - premier, im.width // cote
            x, y = n % colonnes * cote, n // colonnes * cote
            if ignorer(source, x, y):
                continue
            tuile = im.crop((x, y, x + cote, y + cote))
            if miroir & 1:
                tuile = tuile.transpose(Image.TRANSPOSE)
            if miroir & 4:
                tuile = tuile.transpose(Image.FLIP_LEFT_RIGHT)
            if miroir & 2:
                tuile = tuile.transpose(Image.FLIP_TOP_BOTTOM)
            px, py = k % l * 32, (k // l + 1) * 32 - cote
            sortie.alpha_composite(tuile, (px, max(py, 0)), (0, max(-py, 0)))
    return sortie


def effacer_coins(im):
    """Planche grecque : tuiles de toit isolées qui touchent le fronton et le toit de chaume."""
    for zone in ((224, 0, 256, 64), (256, 0, 320, 32), (416, 0, 512, 32), (480, 32, 512, 64),
                 (224, 432, 288, 448), (320, 432, 384, 448), (224, 448, 256, 480), (352, 448, 384, 480)):
        im.paste((0, 0, 0, 0), zone)


def lieux(d):
    # Bateaux (Salvène)
    p = Lot(d, 'bateau', 'oga_lieux')
    flotte = assembler(os.path.join(p.dossier, 'lpc-ship-preview.tmx'))
    yield from p.zones(flotte, '', 'bateaux', {'voilier_un_mat': (64, 0, 560, 530), 'voilier_a_beaupre': (1000, 0, 960, 650),
                                               'grand_voilier_trois_mats': (0, 530, 1300, 870), 'grand_voilier_voiles_ferlees': (1150, 980, 1250, 820)},
                       extraire=principal_objet)
    for f, nom in (('lpc-ship', 'bateau_coques'), ('rigging', 'bateau_mats_et_voiles'), ('lpc-ship-accessories', 'bateau_accessoires'),
                   ('ship-cannon', 'bateau_canons_animes')):
        yield p.planche(nom, 'bateaux', p.image(f + '.png'))
    yield from p.serie([m for m in objets(p.image('lpc-ship-accessories.png')) if max(m.size) <= 130], 'bateau_accessoire', 'bateaux', 'bateau_accessoires')
    # Architecture antique (Lumen)
    p = Lot(d, 'grec', 'oga_lieux')
    im = p.image('LPC_Ancient_Greece_Architecture.png')
    yield p.planche('antique_grec', 'antique', im)
    yield from p.zones(im, 'antique_', 'antique', {
        'colonne_dorique': (0, 0, 32, 128), 'colonne_ionique': (0, 160, 32, 128), 'colonne_corinthienne': (0, 288, 32, 128),
        'pan_de_toit': (512, 72, 96, 120),
        'porte_de_temple': (384, 192, 96, 64), 'porte_monumentale': (512, 192, 96, 64), 'porte_bois': (576, 288, 64, 64),
        'socle_rond': (384, 288, 96, 64), 'autel': (480, 288, 96, 64), 'mosaique_heros': (544, 352, 96, 64),
        'grande_table': (448, 460, 96, 84), 'double_porte': (568, 520, 48, 52)}, 'antique_grec')
    effacer_coins(im)
    yield from p.zones(im, 'antique_', 'antique', {'fronton_tuiles': (224, 0, 288, 192), 'toit_de_chaume': (224, 432, 160, 144)},
                       'antique_grec', principal_objet)
    yield from p.serie(objets(im.crop((224, 256, 640, 288))), 'antique_mobilier', 'antique', 'antique_grec')
    yield from p.serie(objets(im.crop((0, 576, 576, 640))), 'antique_poterie', 'antique', 'antique_grec')
    p = Lot(d, 'romain', 'oga_lieux')
    yield p.planche('antique_aqueduc', 'antique', p.image('LPC_Ancient_Rome_Architecture_aquaduct.png'))
    im = p.image('LPC_Ancient_Rome_Architecture_therme.png')
    yield p.planche('antique_thermes', 'antique', im)
    yield from p.zones(im, 'antique_', 'antique', {
        'bassin_mosaique': (128, 0, 160, 160), 'sol_mosaique': (288, 0, 160, 160), 'colonne_romaine': (0, 0, 32, 96),
        'victoire_marbre': (0, 288, 32, 64), 'victoire_doree': (32, 288, 32, 64), 'lit_romain': (256, 352, 96, 128)}, 'antique_thermes')
    # Désert et maisons de terre (Ardance)
    p = Lot(d, 'adobe', 'oga_lieux')
    im = p.image('adobe-2.png')
    yield p.planche('desert_adobe', 'desert', im)
    yield from p.zones(im, 'desert_', 'desert', {
        'maison_enduite': (0, 0, 96, 160), 'maison_de_brique': (160, 0, 96, 160), 'dome': (0, 160, 128, 128), 'escalier': (448, 64, 64, 64),
        'pergola': (192, 160, 96, 128), 'pergola_voilee': (288, 152, 104, 136), 'tente_de_marche': (396, 160, 108, 120),
        'auvents': (140, 176, 40, 80), 'arcades': (96, 384, 192, 64)}, 'desert_adobe')
    p = Lot(d, 'adobe_maison', 'oga_lieux')
    im = p.image('adobe6.png')
    vert = im.getpixel((2, 2))[:3]
    effacer(im, lambda *c: c == vert)
    yield from p.serie([m for m in objets(im) if min(m.size) > 100], 'desert_maison_montee', 'desert')
    p = Lot(d, 'arabe', 'oga_lieux')
    im = p.image('arabic.png')
    yield p.planche('desert_palais', 'desert', im)
    yield from p.zones(im, 'desert_', 'desert', {'fontaine': (96, 128, 64, 80), 'tapis': (0, 128, 96, 96)}, 'desert_palais')
    yield p.fiche('desert_salle_de_palais', 'desert', p.image('arabic1.png'))
    yield p.fiche('desert_cour_de_palais', 'desert', p.image('arabic2.png'))
    # Temples et ruines : pavés retirés pour isoler chaque bâtiment
    for cle, plan, nom, famille in (('desert', 'desert-ruins', 'desert_ruines', 'desert'), ('jungle', 'jungle-ruins', 'ruines_grises', 'ruines')):
        p = Lot(d, cle, 'oga_lieux')
        im = p.image(plan + '.png')
        yield p.planche(nom, famille, im)
        ville = assembler(os.path.join(p.dossier, plan + '.tmx'),
                          lambda f, x, y: f == plan + '.png' and x < 192 and 704 <= y < 928)
        ville.paste((0, 0, 0, 0), (0, 768, 512 if cle == 'jungle' else 448, 1024))   # salles intérieures
        yield from p.serie([m for m in objets(ville) if min(m.size) > 40 and max(m.size) > 100], nom + '_batiment', famille, nom)
        if cle == 'jungle':
            yield from p.zones(im, 'ruines_grises_', 'ruines', {f'statue_{i + 1}': (i * 32, 928, 32, 96) for i in range(4)}, nom)
        yield from p.serie(objets(im.crop((160 if cle == 'jungle' else 0, 928, 416, 1024))), nom + '_debris', famille, nom)
    # Machines de siège : roues, bâti et bras sont livrés en calques
    p = Lot(d, 'siege', 'oga_lieux')
    for nom, calques in (('catapulte', ['wheels-bg', 'catapult_1', 'wheels-fg']), ('catapulte_renforcee', ['wheels-bg-upgrade', 'catapult-upgrade', 'wheels-fg-upgrade']),
                         ('baliste', ['wheels-bg', 'ballista', 'wheels-fg', 'ballista-arm']),
                         ('baliste_renforcee', ['wheels-bg-upgrade', 'ballista-upgrade', 'wheels-fg-upgrade', 'ballista-arm']),
                         ('canon', ['cannon_4', 'cannon-wheels-fg'])):
        im = p.image(calques[0] + '.png')
        for c in calques[1:]:
            im.alpha_composite(p.image(c + '.png'))
        yield p.planche('siege_' + nom, 'machines_de_guerre', im)
        yield p.fiche(f'siege_{nom}_profil', 'machines_de_guerre', rogner(im.crop((0, 256, 128, 384))), planche='siege_' + nom)


def magenta(r, v, b):   # fond oublié par l'auteur dans les cases vides
    return r > 245 and v < 10 and b > 200


def animaux(d):
    p = Lot(d, 'chevaux', 'oga_animaux')
    for f, nom in (('black', 'noir'), ('brown', 'bai'), ('golden', 'dore'), ('gray', 'gris'), ('white', 'blanc')):
        im, nom = p.image(f'horse-{f}_0.png'), 'cheval_' + nom
        yield p.planche(nom, 'animaux', im)
        yield p.fiche(nom + '_pose', 'animaux', rogner(im.crop((384, 1024, 512, 1152))), planche=nom)
        for ligne, action in ((3, 'galop'), (7, 'marche'), (12, 'broute')):
            yield p.rangee(im, f'{nom}_{action}', 'animaux', ligne, 128, 128, 4, planche=nom)
    p = Lot(d, 'chats_chiens', 'oga_animaux')
    for f, bete, teintes in (('cat_0', 'chat', ('blanc', 'fauve', 'roux', 'noir')), ('dog_2', 'chien', ('blanc', 'brun', 'fauve', 'noir'))):
        im = p.image(f + '.png')
        yield p.planche(bete + 's', 'animaux', im)
        for i, t in enumerate(teintes):
            yield p.rangee(im, f'{bete}_{t}_marche', 'animaux', 0, 32, 32, 3, i * 4, planche=bete + 's')
            yield p.fiche(f'{bete}_{t}_couche', 'animaux', rogner(im.crop((i * 128 + 96, 0, i * 128 + 128, 32))), planche=bete + 's')
    p = Lot(d, 'oiseaux', 'oga_animaux')
    for f, nom in (('1_bluejay', 'geai_bleu'), ('1_brown', 'oiseau_huppe_brun'), ('1_red', 'oiseau_huppe_rouge'), ('1_white', 'oiseau_blanc'),
                   ('1_white_crest', 'oiseau_blanc_huppe'), ('2_black', 'corbeau'), ('2_blue', 'oiseau_bleu'), ('2_brown_1', 'oiseau_brun'),
                   ('2_brown_2', 'oiseau_brun_clair'), ('2_cardinal', 'cardinal'), ('2_eagle', 'aigle'), ('2_red', 'oiseau_rouge'),
                   ('2_white', 'colombe'), ('3_robin_0', 'rouge_gorge'), ('3_sparrow', 'moineau')):
        im = p.image(f'bird_{f}.png')
        yield p.planche(nom, 'animaux', im)
        yield p.rangee(im, nom + '_vol', 'animaux', 3, 32, 32, 3, planche=nom)
        yield p.fiche(nom + '_pose', 'animaux', rogner(im.crop((0, 224, 32, 256))), planche=nom)
    p = Lot(d, 'betes', 'oga_animaux')
    for f, nom, l, h, actions in (
            ('bear, grizzly', 'ours_brun', 64, 64, ((1, 'marche', 5), (5, 'attaque', 3))), ('bear, black', 'ours_noir', 64, 64, ((1, 'marche', 5), (5, 'attaque', 3))),
            ('bear, polar', 'ours_blanc', 64, 64, ((1, 'marche', 5), (5, 'attaque', 3))),
            ('deer, dark buck', 'cerf_sombre', 64, 96, ((2, 'marche', 4),)), ('deer, light buck', 'cerf_clair', 64, 96, ((2, 'marche', 4),)),
            ('deer, dark doe', 'biche_sombre', 64, 96, ((2, 'marche', 4),)), ('deer, light doe', 'biche_claire', 64, 96, ((2, 'marche', 4),)),
            ('fox, woods', 'renard_des_bois', 64, 64, ((1, 'marche', 4),)), ('fox, arctic', 'renard_blanc', 64, 64, ((1, 'marche', 4),)),
            ('lion', 'lion', 64, 64, ((2, 'marche', 5),)), ('lioness', 'lionne', 64, 64, ((2, 'marche', 5),)),
            ('mouse, gray', 'souris_grise', 32, 32, ()), ('mouse, white', 'souris_blanche', 32, 32, ())):
        im = effacer(p.image(f + '.png'), magenta)
        yield p.planche(nom, 'animaux', im)
        for ligne, action, n in actions:
            yield p.rangee(im, f'{nom}_{action}', 'animaux', ligne, l, h, n, planche=nom)
    p.auteurs = 'Sevarihk, adapté par tapatilorenzo'
    for f, nom, famille in (('dog, shiba (Sevarihk)', 'chien_shiba', 'animaux'), ('giant rat (Sevarihk)', 'rat_geant', 'creatures'),
                            ('mushroom walker (Sevarihk)', 'champignon_marcheur', 'creatures'),
                            ('mushroom walker, fly amanita (Sevarihk)', 'champignon_marcheur_amanite', 'creatures')):
        yield p.planche(nom, famille, effacer(p.image(f + '.png'), magenta))
    p = Lot(d, 'profil', 'oga_animaux')
    for f, nom, l, actions in (('Bear', 'ours', 64, ('Idle', 'Walk', 'Run')), ('Boar', 'sanglier', 64, ('Idle', 'Walk', 'Run')),
                               ('Deer', 'cerf', 72, ('Idle', 'Walk', 'Run')), ('Fox', 'renard', 64, ('Idle', 'Walk', 'Run')),
                               ('Rabbit', 'lapin', 32, ('Idle', 'Hop', 'Run')), ('Wolf', 'loup', 64, ('Howl', 'Walk', 'Run'))):
        for a in actions:
            im = p.image(f'{f}_{a}.png')
            francais = {'Idle': 'attente', 'Walk': 'marche', 'Run': 'course', 'Hop': 'saut', 'Howl': 'hurle'}[a]
            yield p.fiche(f'profil_{nom}_{francais}', 'animaux', im, type='animation')
            if a in ('Idle', 'Howl'):
                yield p.fiche(f'profil_{nom}', 'animaux', rogner(im.crop((0, 0, l, im.height))))
    p = Lot(d, 'hiver', 'oga_animaux')
    im = p.image('Winter Birds_1.png')
    yield p.planche('oiseaux_d_hiver', 'animaux', im)
    yield from p.serie(objets(im), 'oiseau_d_hiver', 'animaux', 'oiseaux_d_hiver')


# objets collés à un bout de tuile, ou trop modernes pour Varennes (poubelles, tuyaux)
HYPTOSIS_ECARTES = {'hyptosis_a': {1, 2, 8, 42, 43, 61}, 'hyptosis_b': {34, 40, 54, 72}}


def tuiles(d):
    p = Lot(d, 'slates', 'oga_tuiles')
    im = p.image(PACKS['slates'][3][0])
    im.paste((0, 0, 0, 0), (0, 0, im.width, 32))   # titre de la planche
    yield p.planche('slates', 'terrains', im)
    yield p.fiche('slates_roue_de_moulin', 'metiers', bande([im.crop((1536, y, 1600, y + 96)) for y in range(352, 736, 96)]), type='animation', planche='slates')
    yield p.fiche('slates_ailes_de_moulin', 'metiers', bande([im.crop((1600, y, 1664, y + 64)) for y in range(352, 608, 64)]), type='animation', planche='slates')
    yield from p.zones(im, 'slates_', 'metiers', {'rails_de_mine': (1600, 608, 64, 128)}, 'slates')
    yield from p.zones(im, 'slates_', 'bateaux', {'bateau_petit': (1408, 96, 128, 64), 'bateau_grand': (1536, 32, 128, 128)}, 'slates', principal_objet)
    yield from p.zones(im, 'slates_', 'architecture', {'etals_de_marche': (1664, 64, 128, 32), 'tente_rouge': (1408, 160, 128, 84), 'tente_bleue': (1664, 160, 128, 84),
                                                       'fanions': (1664, 320, 128, 64)}, 'slates')
    yield from p.serie((rogner(im.crop((x, y, x + 32, y + 32))) for y in range(384, 576, 32) for x in range(1664, 1792, 32)), 'slates_enseigne', 'architecture', 'slates')
    yield from p.serie(objets(im.crop((256, 224, 384, 352))), 'slates_buisson_et_rocher', 'nature', 'slates')
    yield from p.serie(objets(im.crop((256, 576, 512, 704))), 'slates_arbre', 'nature', 'slates')
    yield from p.zones(im, 'slates_', 'nature', {'bosquet_de_sapins': (256, 416, 128, 128), 'bosquet_de_chenes': (384, 416, 128, 128)}, 'slates')
    yield from p.serie(objets(im.crop((1664, 576, 1792, 736))), 'slates_objet', 'objets', 'slates')
    p = Lot(d, 'hyptosis', 'oga_tuiles')
    for f, nom in (('hyptosis_til-art-batch-2.png', 'hyptosis_a'), ('hyptosis_tile-art-batch-3_0.png', 'hyptosis_b')):
        im = p.image(f)
        yield p.planche(nom, 'terrains', im)

        def isole(m):   # un vrai objet détouré, pas un bloc de tuiles pleines
            plein = sum(a > 0 for a in m.getchannel('A').tobytes()) / (m.width * m.height)
            return max(m.size) <= 170 and plein < 0.93 and plein * m.width * m.height > 90
        morceaux = [m for m in objets(im) if isole(m)]
        for i, m in enumerate(morceaux, 1):
            if i not in HYPTOSIS_ECARTES[nom]:
                yield p.fiche(f'{nom}_objet_{i:02d}', 'decor_exterieur', m, planche=nom)


def principal():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    d = os.path.abspath(sys.argv[1])
    telecharger(d)
    pieces = [*lieux(d), *animaux(d), *tuiles(d)]
    nouvelles = enregistrer(pieces, SOURCES)
    for cle in SOURCES:
        print(cle, ':', sum(p['source'] == cle for p in nouvelles), 'pièces')


if __name__ == '__main__':
    principal()
