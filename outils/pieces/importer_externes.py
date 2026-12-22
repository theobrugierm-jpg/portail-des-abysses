"""Importe des pièces de pixel art libres (CC0 / CC-BY / OGA-BY) dans pieces/externes/.

Sources (à cloner à part, hors du dépôt) :
  LPC : https://github.com/LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator
        (CREDITS.csv donne auteurs et licence de chaque image ; on écarte tout ce qui n'est
        disponible qu'en CC-BY-SA ou GPL, pour ne pas imposer ces licences à nos sprites)
  DCSS : https://github.com/crawl/tiles  (export « releases/Nov-2015 » des tuiles placées en CC0)

Usage (depuis la racine du dépôt) :
  python3 outils/pieces/importer_externes.py <dossier_clone_lpc> <dossier_clone_tiles>

Ce que fait le script :
  - LPC : prend l'image « vue de profil, tournée vers la droite » (4e rangée, 1re image de walk.png),
    superpose la couche arrière (bg) et avant (fg) si elles existent, recadre au plus juste.
    Les pièces LPC sont à la même échelle que nos sprites (tête ≈ 18-20 px) : aucun redimensionnement.
  - DCSS : armes (hand1) et boucliers (hand2) du personnage, recadrés, taille d'origine.
  - Écrit pieces/externes/<source>/<famille>/<nom>.png, la liste « externes » de pieces/catalogue.json
    et pieces/CREDITS.md (auteurs et licences, obligatoires pour OGA-BY et CC-BY).
"""
import csv, io, os, re, subprocess, sys
from PIL import Image
from catalogue_externes import enregistrer

# --- LPC : quelles pièces garder -------------------------------------------------
LPC_PREFIXES = ['hair/', 'beards/', 'hat/accessory/', 'hat/helmet/', 'hat/magic/', 'hat/pirate/cavalier',
                'hat/pirate/tricorne/basic', 'shield/', 'weapon/', 'feet/boots', 'feet/shoes', 'legs/',
                'neck/amulet/star', 'head/heads/human', 'head/nose']
LPC_EXCLUS = [r'^shield/heater/original', r'^shield/heater/revised/pattern', r'/trim$', r'^shield/two_engrailed/trim',
              r'/stitching$', r'/thatching$', r'^weapon/sword/arming']
LPC_PREFERE = ['iron', 'steel', 'brown', 'leather', 'base', 'silver']
FAMILLES = {'hair': 'cheveux', 'beards': 'barbes', 'hat': 'coiffes', 'shield': 'boucliers', 'weapon': 'armes',
            'feet': 'pieds', 'legs': 'jambes', 'neck': 'bijoux', 'head': 'tetes'}
INTERDIT = ('SA', 'GPL')


def licence_libre(l):
    return l.strip() and not any(k in l for k in INTERDIT)


def git_lire(dossier, chemin):
    """Lit un fichier du clone par git (marche aussi avec un clone partiel, sans tout extraire)."""
    return subprocess.run(['git', '-C', dossier, 'show', 'HEAD:' + chemin], capture_output=True, check=True).stdout


def lpc(dossier):
    texte = git_lire(dossier, 'CREDITS.csv').decode('utf-8')
    cred = {x['filename'].strip(): x for x in csv.DictReader(io.StringIO(texte))}
    fichiers = subprocess.run(['git', '-C', dossier, 'ls-tree', '-r', '--name-only', 'HEAD', 'spritesheets'],
                              capture_output=True, text=True, check=True).stdout.split()
    groupes = {}
    for f in (x[len('spritesheets/'):] for x in fichiers):
        if not any(f.startswith(p) for p in LPC_PREFIXES) or '/walk' not in f:
            continue
        c = cred.get(f) or cred.get(re.sub(r'/walk/[^/]+\.png$', '/walk.png', f))
        if not c or not licence_libre(c['licenses']):
            continue
        cle = re.sub(r'/walk(/[^/]+)?\.png$', '', f)
        cle = re.sub(r'/(fg|bg|foreground|background|behind)(?=/|$)', '', cle)
        cle = re.sub(r'/(male|female|thin|teen|adult|universal)(?=/|$)', '', cle)
        if any(s in cle for s in ('attack_', 'slash', 'female', 'child')) or any(re.search(e, cle) for e in LPC_EXCLUS):
            continue
        groupes.setdefault(cle, []).append((f, c))
    pieces = []
    for cle, lst in sorted(groupes.items()):
        arriere = lambda f: '/bg/' in f or 'background' in f or 'behind' in f
        def rang(fc):
            f = fc[0]; m = re.search(r'/walk/([^/]+)\.png$', f)
            return (arriere(f), 'female' in f, LPC_PREFERE.index(m.group(1)) if m and m.group(1) in LPC_PREFERE else 9)
        lst.sort(key=rang)
        fg, c = lst[0]
        variante = fg.rsplit('/', 1)[1]
        bg = next((b for b, _ in lst if arriere(b) and b.rsplit('/', 1)[1] == variante), None)
        src = lambda p: Image.open(io.BytesIO(git_lire(dossier, 'spritesheets/' + p))).convert('RGBA')
        im_fg = src(fg); h = im_fg.height // 4
        img = Image.new('RGBA', (h, h))
        for p in ([bg] if bg else []) + [fg]:  # 4e rangée = tourné vers la droite, 1re image = debout
            img.alpha_composite(src(p).crop((0, 3 * h, h, 4 * h)))
        if not img.getbbox():
            continue
        parties = cle.split('/')
        nom = 'lpc_' + '_'.join(parties[1:] if parties[0] != 'head' else parties[2:])
        pieces.append({'nom': nom, 'famille': FAMILLES[parties[0]], 'source': 'lpc', 'image': img.crop(img.getbbox()),
                       'licence': c['licenses'].strip(), 'auteurs': c['authors'].strip(),
                       'liens': [u for u in c['urls'].strip().split(',') if u], 'origine': fg})
    return pieces


def dcss(dossier):
    base = os.path.join(dossier, 'releases', 'Nov-2015', 'player')
    # Sécurité en plus : écarter toute tuile listée comme « licence inconnue » par le dépôt crawl/tiles
    inconnues = set(re.findall(r'player/(hand[12]/[\w-]+\.png)', git_lire(dossier, 'TILES_UNDER_UNKNOWN_LICENSE.md').decode('utf-8')))
    pieces = []
    for sous, fam in (('hand1', 'armes'), ('hand2', 'boucliers')):
        for f in sorted(os.listdir(os.path.join(base, sous))):
            if not f.endswith('.png') or f'{sous}/{f}' in inconnues:
                continue
            img = Image.open(os.path.join(base, sous, f)).convert('RGBA')
            if not img.getbbox():
                continue
            pieces.append({'nom': 'dcss_' + f[:-4], 'famille': fam, 'source': 'dcss', 'image': img.crop(img.getbbox()),
                           'licence': 'CC0', 'auteurs': 'Artistes de Dungeon Crawl Stone Soup (voir ARTISTS.md)',
                           'liens': ['https://github.com/crawl/tiles'], 'origine': f'player/{sous}/{f}'})
    return pieces


SOURCES = {
    'lpc': {'nom': 'Liberated Pixel Cup (LPC), générateur universel',
            'url': 'https://github.com/LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator',
            'note': 'Vue de profil tournée vers la droite, même échelle que nos sprites (tête ≈ 18-20 px). '
                    'Contour noir et lumière venant du haut : à recolorer avec nos rampes et à passer au contour sélectif.'},
    'dcss': {'nom': 'Dungeon Crawl Stone Soup, tuiles du personnage (export CC0 de nov. 2015)',
             'url': 'https://github.com/crawl/tiles',
             'note': 'Armes et boucliers dessinés pour une poupée de face en 32×32 : plus petits et plus simples, '
                     'utiles comme formes de départ.'},
}


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    for cle, dos in (('lpc', sys.argv[1]), ('dcss', sys.argv[2])):
        SOURCES[cle]['version'] = subprocess.run(['git', '-C', dos, 'rev-parse', '--short', 'HEAD'],
                                                 capture_output=True, text=True).stdout.strip()
    tout = lpc(sys.argv[1]) + dcss(sys.argv[2])
    liste = enregistrer(tout, SOURCES)
    from collections import Counter
    print(len(liste), 'pièces externes :', dict(Counter((p['source'], p['famille']) for p in liste)))
