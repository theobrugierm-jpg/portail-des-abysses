"""Rassemble toutes les images du projet pour le Labo des sprites (page privée, hors du site public).

Usage : python3 outils/labo/construire.py <dossier de sortie> [dossier jeu-gacha des fichiers privés du projet]

Écrit dans le dossier de sortie : la page (outils/labo/page/), donnees/catalogue.json (une fiche par ligne) et
donnees/p-NNN.json (images PNG en base64, par paquets d'environ 1 Mo, chargés seulement quand on les regarde).
Les images privées (références de Théo, icônes Raven, sprites du chapitre en cours) ne sont lues que dans le dossier
privé : rien de tout cela n'est copié dans le dépôt.
Une image agrandie (chaque point répété n fois) est ramenée à ses vrais pixels ; la fiche garde « ech » = n.
"""
import base64, glob, io, json, os, re, shutil, sys, unicodedata, zipfile
import numpy as np
from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__)); DEPOT = os.path.dirname(os.path.dirname(ICI))
SORTIE = os.path.abspath(sys.argv[1]); PRIVE = sys.argv[2] if len(sys.argv) > 2 else None
FICHES, PAQUETS, VUS = [], [[]], set()


def slug(t):
    t = unicodedata.normalize('NFD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


def joli(nom):
    t = re.sub(r'[_-]+', ' ', nom).strip()
    return t[:1].upper() + t[1:]


def vrais_pixels(im):
    """Plus grand n tel que l'image soit faite de carrés n×n unis (1 si elle est déjà à sa vraie taille)."""
    a = np.array(im); h, l = a.shape[:2]
    a = a.copy(); a[a[..., 3] == 0] = 0
    v = a.view(np.uint32)[..., 0]
    for n in (12, 10, 9, 8, 6, 5, 4, 3, 2):
        if h % n or l % n or h // n < 8 or l // n < 8: continue
        p = v[::n, ::n]
        if np.array_equal(np.repeat(np.repeat(p, n, 0), n, 1), v): return im.resize((l // n, h // n), Image.NEAREST), n
    return im, 1


def ajouter(im, nom, coll, groupe, famille, fichier='', reduire=True, **plus):
    """coll : persos, anims, pieces, betes, decors, libre, prive."""
    im = im.convert('RGBA'); brut = None
    if isinstance(plus.get('brut'), bytes): brut = plus.pop('brut')
    ech = 1
    if reduire and 'case' not in plus: im, ech = vrais_pixels(im)
    if brut is None or ech > 1:
        t = io.BytesIO(); im.save(t, 'PNG', optimize=True); brut = t.getvalue()
    ident = base = slug(f'{coll}-{nom}' if coll == 'persos' else f'{coll}-{groupe}-{nom}')[:110]; n = 2
    while ident in VUS: ident = f'{base}-{n}'; n += 1
    VUS.add(ident)
    b = base64.b64encode(brut).decode()
    if PAQUETS[-1] and (sum(map(len, PAQUETS[-1])) + len(b) > 1_100_000 or PAQUETS[-1] and FICHES[-1]['coll'] != coll): PAQUETS.append([])
    PAQUETS[-1].append(b)
    f = dict(id=ident, nom=joli(nom), coll=coll, groupe=groupe, famille=famille, l=im.width, h=im.height, p=[len(PAQUETS) - 1, len(PAQUETS[-1]) - 1])
    if fichier: f['fichier'] = fichier
    if coll == 'persos': x, y, u, v = im.getchannel('A').getbbox(); f['plein'] = [x, y, u - x, v - y]
    if ech > 1: f['ech'] = ech
    f.update({k: v for k, v in plus.items() if v not in (None, '', [])})
    FICHES.append(f)
    return ident


def ouvrir(chemin):
    return Image.open(os.path.join(DEPOT, chemin))


# ---------- Nos personnages : les sprites maîtres, à leur vraie toile ----------
S = 'outils/sprites-ia/'
PERSOS = [
    ('Elodie', 'elodie', [('elodie-f1', 'Forme 1, fermière'), ('elodie-f2', 'Forme 2, bûcheronne'), ('elodie-f3', 'Forme 3, gardienne du Bosquet'), ('elodie-f4', 'Forme 4, Cœur-de-Roc')]),
    ('Lisa', 'lisa', [('lisa-f1', 'Forme 1, chasseuse'), ('lisa-f2', 'Forme 2, pisteuse'), ('lisa-f3', 'Forme 3, archère de cendre'), ('lisa-f4', "Forme 4, Flèche d'Erigne")]),
    ('Tobie', 'tobie', [('tobie-f1', "Forme 1, cadet d'Ardance"), ('tobie-f2', 'Forme 2, soldat de ligne'), ('tobie-f3', 'Forme 3, officier'), ('tobie-f4', 'Forme 4, porteur de Cendrelame')]),
    ('Robin', 'robin', [('robin-f1', 'Forme 1, le fromager'), ('robin-f2', 'Forme 2, Maître Croûtard'), ('robin-f3', "Forme 3, affineur d'orages"), ('robin-f4', 'Forme 4, le Grand Fromager'), ('robin-golem-1', 'Crouti'), ('robin-golem-2', 'Golem moyen'), ('robin-golem-3', 'Gros golem')]),
    ('Samson', 'samson', [('samson-f1', 'Forme 1, commandant'), ('samson-f2', 'Forme 2, éveillé'), ('samson-acier-f1', 'Acier bleu nuit 1'), ('samson-acier-f2', 'Acier bleu nuit 2')]),
    ('Ormond', 'ormond', [('ormond-f1', 'Forme de base'), ('ormond-f2', 'Seigneur des Cimes')]),
    ('Mâchefer', 'machefer', [('machefer-assis', 'Assis'), ('machefer-marche', 'En marche'), ('machefer-dresse', 'Dressé'), ('machefer-endormi', 'Endormi'), ('machefer-gardien', 'Gardien des Cimes')]),
    ('Christine', 'christine', [('mere-elodie', 'Fermière'), ('mere-elodie-guerre', 'Tenue de guerre')]),
    ("Le père d'Elodie", 'pere', [('pere-elodie', 'Provisoire')]),
    ("L'étranger", 'etranger', [('etranger-geste', 'Main levée'), ('etranger-clos', 'Manteau refermé'), ('etranger-depart', "Il s'en va"), ('etranger-geste-sans-capuche', 'Main levée, tête nue'), ('etranger-clos-sans-capuche', 'Manteau refermé, tête nue'), ('etranger-depart-sans-capuche', "Il s'en va, tête nue")]),
    ('Eris', 'eris', [('eris', 'Gardienne du phare')]),
    ('Gérard', 'gerard', [('gerard', 'Vieux marin')]),
    ('Théo le pêcheur', 'theo', [('theo-f1', 'Forme 1'), ('theo-f2', 'Forme 2'), ('theo-f3', 'Forme 3'), ('theo-f4', 'Forme 4')]),
    ('Bastien', 'bastien', [('bastien-f1', 'Poseur de clôtures'), ('bastien-f2', 'Tenue de combat')]),
    ('Naïa', 'naia', [('naia', 'Mage d\'eau')]),
    ('Léna', 'lena', [('lena', 'Peintre de Morne'), ('lena-ombre', 'Avec sa magie')]),
    ('Elise', 'elise', [('elise', 'Mage de Lumen'), ('elise-fil', 'Avec sa magie')]),
    ('Les villageois', 'villageois', [('aubergiste', 'Aubergiste'), ('scieur', 'Scieur'), ('marchand', 'Marchand de peaux'), ('lavandiere', 'Lavandière')]),
]
for perso, _, formes in PERSOS:
    for f, titre in formes:
        ajouter(ouvrir(S + f + '.png'), f'{perso}, {titre[:1].lower() + titre[1:]}' if f != 'robin-golem-1' else 'Crouti', 'persos', perso, 'personnage', S + f + '.png', reduire=False, court=titre)

EN_COURS = {'persos': [], 'anims': []}       # sprites pas encore publiés : leur liste reste hors du dépôt
if PRIVE and os.path.exists(os.path.join(PRIVE, 'labo/en-cours.json')): EN_COURS = json.load(open(os.path.join(PRIVE, 'labo/en-cours.json'), encoding='utf-8'))
for p in EN_COURS['persos']:
    im = Image.open(os.path.join(PRIVE, p['fichier'])).convert('RGBA')
    if p.get('case'): im = im.crop((0, 0, p['case'], im.height))      # première image d'une planche
    ajouter(im, f"{p['qui']}, {p['titre'][:1].lower() + p['titre'][1:]}", 'persos', p['qui'], 'personnage', 'projet : ' + p['fichier'], reduire=False, court=p['titre'], etat=p['etat'])

# ---------- Nos animations (planches de cases) ----------
QUI = {'elodie': 'Elodie', 'lisa': 'Lisa', 'christine': 'Christine', 'pere': "Le père d'Elodie", 'aubergiste': 'Les villageois', 'scieur': 'Les villageois',
       'marchand': 'Les villageois', 'lavandiere': 'Les villageois', 'loup': 'Bêtes', 'cerf': 'Bêtes', 'biche': 'Bêtes', 'samson': 'Samson', 'eris': 'Eris', 'gerard': 'Gérard'}
cotes = {'feu': [48, 56], 'feu-bas': [48, 56]}
for js in glob.glob(os.path.join(DEPOT, 'plateforme/aventures/*.js')):
    for m in re.finditer(r"img: '([\w-]+)'[^\n]*?cote: \[(\d+), (\d+)\]", open(js, encoding='utf-8').read()): cotes[m[1]] = [int(m[2]), int(m[3])]
def animation(chemin, nom, case, fichier, duree=140, coll_groupe=None, **k):
    im = Image.open(chemin); c = case
    if im.width % c[0] or im.height % c[1]: c = [im.width, im.height]
    n = (im.width // c[0]) * (im.height // c[1])
    plus = dict(case=c, images=n, duree=duree) if n > 1 else {}
    ajouter(im, nom, 'anims', coll_groupe or QUI.get(slug(nom).split('-')[0], 'Objets et souvenirs'), 'animation', fichier, reduire=False, **plus, **k)
for c in sorted(glob.glob(os.path.join(DEPOT, 'plateforme/img/aventure/gestes/*.png'))):
    nom = os.path.basename(c)[:-4]; h = Image.open(c).height
    case = cotes.get(nom) or ([96, 80] if h % 80 == 0 else [108, 76] if h == 76 else [Image.open(c).width, h])
    animation(c, nom, case, 'plateforme/img/aventure/gestes/' + nom + '.png')
for f, case, d in [('elodie-anim', [80, 64], 150), ('eris-attente', [64, 64], 200), ('gerard-attente', [64, 64], 200), ('lisa-f4-anim', [64, 64], 150), ('samson-f2-anim', [96, 96], 150), ('samson-acier-f2-anim', [96, 96], 150), ('samson-estoc', [184, 96], 90)]:
    animation(os.path.join(DEPOT, S + f + '.png'), f, case, S + f + '.png', d)
animation(os.path.join(DEPOT, 'plateforme/img/aventure/pere-affute.png'), 'pere-affute', [64, 64], 'plateforme/img/aventure/pere-affute.png')
for p in EN_COURS['anims']:
    animation(os.path.join(PRIVE, p['fichier']), os.path.basename(p['fichier'])[:-4] + ' animé', [p['case'], p['case']], 'projet : ' + p['fichier'], 120, p['qui'], etat=p['etat'])

# ---------- Nos pièces détachées et nos décors ----------
CAT = json.load(open(os.path.join(DEPOT, 'pieces/catalogue.json'), encoding='utf-8'))
NOMS = {'tobie': 'Tobie', 'lisa': 'Lisa', 'elodie': 'Elodie', 'elodie_grand': 'Elodie, grand format', 'robin': 'Robin', 'samson': 'Samson', 'theo': 'Théo le pêcheur', 'bastien': 'Bastien', 'naia': 'Naïa', 'lena': 'Léna', 'elise': 'Elise', 'etranger': "L'étranger",
        'machefer': 'Mâchefer', 'mere_elodie': 'Christine', 'eris': 'Eris', 'gerard': 'Gérard', 'ormond': 'Ormond', 'exemples': 'Exemples de Théo', 'carte': 'Carte de Varennes', 'village': 'Champirault'}
faits = set()
for p in CAT['nos_sprites']:
    if p['fichier'] in faits: continue
    faits.add(p['fichier'])
    im = ouvrir('pieces/' + p['fichier']); decor = p['source'] in ('carte', 'village')
    if p['famille'] == 'personnages' and p['source'] != 'elodie_grand': continue      # déjà en vitrine, à la vraie toile
    ajouter(im, p['nom'], 'decors' if decor else 'pieces', NOMS.get(p['source'], p['source']), p['famille'], 'pieces/' + p['fichier'], reduire=decor, note=p.get('usage'))
for r in CAT['pieces']:
    im = ouvrir(f"pieces/png/{r['nom']}.png"); ajouter(im, r['nom'], 'pieces', 'Pièces de base', r['famille'], f"pieces/png/{r['nom']}.png", reduire=False, note=r['usage'])
for dossier, groupe in [('lieux', 'Villes et villages'), ('interieurs', 'Intérieurs'), ('aventure', "Décors de l'aventure")]:
    for c in sorted(glob.glob(os.path.join(DEPOT, 'plateforme/img', dossier, '*.png'))):
        nom = os.path.basename(c)[:-4]
        if nom.startswith(('pere-', 'elodie-')): continue
        ajouter(Image.open(c), nom, 'decors', groupe, 'décor', f'plateforme/img/{dossier}/{nom}.png')

# ---------- Bestiaire et apprentis (ancien style : grilles de caractères et palettes, dans anciens-sprites.json) ----------
ANCIENS = json.load(open(os.path.join(ICI, 'anciens-sprites.json'), encoding='utf-8'))
def peindre(g, pal):
    """Le contour « o » prend la teinte sombre de la matière voisine."""
    im = Image.new('RGBA', (len(g[0]), len(g))); hx = lambda v: tuple(int(v[k:k + 2], 16) for k in (1, 3, 5))
    for y, r in enumerate(g):
        for x, c in enumerate(r):
            if c == '.': continue
            if c == 'o':
                v = [hx(pal[g[y + b][x + a]]) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= y + b < len(g) and 0 <= x + a < len(r) and g[y + b][x + a] not in '.o' and g[y + b][x + a] in pal]
                t = tuple(round(u * .42) for u in min(v, key=sum)) if v else (26, 16, 18)
            else: t = hx(pal.get(c, '#ff00ff'))
            im.putpixel((x, y), t + (255,))
    return im
for k, v in ANCIENS['betes'].items():
    if 'g' in v: ajouter(peindre(v['g'], v['p']), k[:-2] + ' (version corrompue)' if k.endswith('_c') else k, 'betes', "Bêtes d'Erigne", 'bête', f'outils/labo/anciens-sprites.json (betes, {k})', reduire=False)
HEROS = ANCIENS['apprentis']
for k, v in HEROS['H'].items():
    ajouter(peindre(v, HEROS['P']), {'theo': 'Théo', 'lena': 'Léna', 'elise': 'Elise'}.get(k, k), 'betes', 'Apprentis, ancien style', 'apprenti', f'outils/labo/anciens-sprites.json (apprentis, {k})', reduire=False)

# ---------- Bibliothèque libre ----------
for p in sorted(CAT['externes'], key=lambda p: (p['famille'], p['source'])):
    c = os.path.join(DEPOT, 'pieces', p['fichier']); plus = {}
    if p.get('images') and p.get('case'): plus = dict(case=p['case'], images=p['images'], duree=p.get('durees') or 100)
    im = Image.open(c)
    brut = open(c, 'rb').read() if im.format == 'PNG' else None
    ajouter(im, re.sub(r'^(lpc|dcss)_', '', p['nom']), 'libre', CAT['sources_externes'][p['source']]['nom'].split(',')[0], p['famille'].replace('_', ' '), 'pieces/' + p['fichier'],
            reduire=False, brut=brut, licence=p['licence'], auteurs=p['auteurs'], lien=(p.get('liens') or [''])[0], **plus)

# ---------- Privé : références de Théo et icônes Raven ----------
if PRIVE:
    R = os.path.join(PRIVE, 'pieces-externes/references-theo/')
    for c in sorted(glob.glob(R + 'sprites/**/*.png', recursive=True)) + sorted(glob.glob(R + 'pieces/**/*.png', recursive=True)):
        rel = os.path.relpath(c, R); d = os.path.dirname(rel).split('/'); entier = d[0] == 'sprites'
        ajouter(Image.open(c), os.path.basename(c)[:-4], 'prive', 'Tes références' if entier else 'Tes références, en pièces', d[-1] if len(d) > 1 else 'sprite entier', 'projet : pieces-externes/references-theo/' + rel, reduire=False,
                licence='Auteur inconnu : inspiration seulement')
    z = zipfile.ZipFile(glob.glob(R + '../raven/*.zip')[0])
    for n in sorted(z.namelist()):
        if '/Separated Files/32x32/' in n and n.endswith('.png'):
            b = z.read(n); ajouter(Image.open(io.BytesIO(b)), os.path.basename(n)[:-4], 'prive', 'Icônes Raven', 'icônes', 'projet : pieces-externes/raven/ ' + os.path.basename(n), reduire=False, brut=b,
                    licence="Projet gratuit seulement, ne pas redistribuer le pack", auteurs='Clockwork Raven Studios')

# Où un personnage apparaît ailleurs : ses planches d'animation, à reprendre si on déplace ses pixels
for f in FICHES:
    if f['coll'] == 'persos':
        a = [g['id'] for g in FICHES if g['coll'] == 'anims' and g['groupe'] == f['groupe']]
        if a: f['anims'] = a

if os.path.isdir(SORTIE): shutil.rmtree(SORTIE)
shutil.copytree(os.path.join(ICI, 'page'), SORTIE); os.makedirs(SORTIE + '/donnees')
with open(SORTIE + '/donnees/catalogue.json', 'w', encoding='utf-8') as s:
    s.write('[\n' + ',\n'.join(json.dumps(f, ensure_ascii=False, separators=(',', ':')) for f in FICHES) + '\n]\n')
json.dump(CAT['rampes'], open(SORTIE + '/donnees/rampes.json', 'w'))
for i, p in enumerate(PAQUETS): json.dump(p, open(f'{SORTIE}/donnees/p-{i:03}.json', 'w'), separators=(',\n', ':'))
import collections
print(len(FICHES), 'images,', len(PAQUETS), 'paquets', dict(collections.Counter(f['coll'] for f in FICHES)))
