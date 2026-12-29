# Génère plateforme/donnees/atlas.js : royaumes, régions, lieux et zones cliquables de la carte de Varennes.
# Sources : plateforme/sources/atlas-varennes.md (texte de l'atlas), lieux-v6.json (positions des lieux) et
# zones-v6.json (à quelle région appartient chaque case de la carte). Les deux derniers sortent de outils/carte/carte_v6.py.
# Usage (depuis la racine du dépôt) : python3 outils/plateforme/generer_atlas.py
import numpy as np, json, re, os, unicodedata

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(RACINE, 'plateforme', 'sources')
SORTIE = os.path.join(RACINE, 'plateforme', 'donnees', 'atlas.js')
Z = json.load(open(os.path.join(SRC, 'zones-v6.json'), encoding='utf-8'))
W0, H0 = Z['largeur'], Z['hauteur']
CASES = np.array([[int(v) for v in r.split()] for r in Z['grille']])

# ---------- texte de l'atlas ----------
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    s = re.sub(r"\(.*?\)", '', s); s = s.replace('’', "'")
    s = re.sub(r"^(le |la |les |l')", '', s.strip())
    return re.sub(r'[^a-z]', '', s)
def propre(s):
    s = s.replace('’', "'").replace('\\~', '~').strip()
    return s

md = open(os.path.join(SRC, 'atlas-varennes.md'), encoding='utf-8').read().replace('’', "'").replace(' ◇', '')      # ◇ = lieu nouveau, texte à relire
lieux = json.load(open(os.path.join(SRC, 'lieux-v6.json'), encoding='utf-8'))
par_nom = {norm(l['nom']): l for l in lieux}
par_nom[norm('La cité engloutie')] = next(l for l in lieux if l['id'] == 'cite-engloutie')
par_nom[norm("Archipel des Brumes")] = next(l for l in lieux if l['id'] == 'phare-brumes')

ROY_ID = {'Erigne': 'erigne', 'Salvène': 'salvene', "Ardance": 'ardance', 'Lumen': 'lumen', 'Morne': 'morne', 'Cités Franches': 'cites'}
royaumes = []
for bloc in re.split(r'\n## \d+\. ', md)[1:]:
    titre, corps = bloc.split('\n', 1)
    nom = re.sub(r"\s*\(.*\)", '', titre).replace("Royaume d'", '').replace("Empire d'", '').strip()
    rid = ROY_ID[nom]
    corps = corps.split('\n---')[0]
    parts = re.split(r'\n### ', corps)
    intro = [propre(p) for p in parts[0].strip().split('\n\n') if p.strip()]
    reliefs = ''
    regs = []
    for p in parts[1:]:
        lignes = p.strip().split('\n')
        rnom = re.sub(r'^Région \d+ · ', '', lignes[0]); rnom = re.sub(r"\s*\(.*\)", '', rnom).strip()
        desc, items = '', []
        for li in lignes[1:]:
            li = li.strip()
            if li.startswith('**Reliefs'): reliefs = propre(re.sub(r'\*\*', '', li)); continue
            if li.startswith('- **'):
                m = re.match(r"- \*\*(.+?)\*\*\s*(🔒)?\s*(?:\(.*?\))?\s*:\s*(.+)$", li)
                if not m: continue
                inom, cache, texte = m.group(1), m.group(2), m.group(3)
                if cache: continue
                persos = []
                mp = re.search(r"\s\*([^*]+)\*\s*$", texte)
                if mp:
                    persos = [x.strip(' .') for x in re.split(r',| et ', mp.group(1)) if x.strip(' .')]
                    texte = texte[:mp.start()]
                texte = propre(re.sub(r'\*\*', '', texte)); texte = texte[:1].upper() + texte[1:]
                items.append(dict(nom=inom, texte=texte, persos=persos))
            elif li and not desc:
                desc = propre(li)
        regs.append(dict(nom=rnom, desc=desc, items=items))
    royaumes.append(dict(id=rid, nom=nom, titre=titre.strip(), intro=intro, reliefs=reliefs, regions=regs))

# ---------- zones (index 240x170) ----------
zones = [None]
CLE = {tuple(z): i for i, z in enumerate(Z['zones']) if z}
for R in royaumes:
    for rg in R['regions']:
        rg['zone'] = len(zones); zones.append((R['id'], rg['nom']))
code = np.zeros((H0, W0), int)
for i, (rid, rn) in enumerate(zones[1:], 1):
    code[CASES == CLE.pop((rid, rn), -1)] = i
assert not CLE, CLE      # région dessinée sur la carte mais absente de l'atlas
manq = [z for i, z in enumerate(zones[1:], 1) if not (code == i).any()]
assert not manq, manq
def bbox(m):
    yy, xx = np.nonzero(m)
    return [round(xx.min() / W0 * 100, 2), round(yy.min() / H0 * 100, 2), round((xx.max() + 1) / W0 * 100, 2), round((yy.max() + 1) / H0 * 100, 2)]
def centre(m):
    yy, xx = np.nonzero(m)
    return [round((xx.mean() + .5) / W0 * 100, 2), round((yy.mean() + .5) / H0 * 100, 2)]
for R in royaumes:
    ids = [rg['zone'] for rg in R['regions']]
    R['bbox'] = bbox(np.isin(code, ids)); R['centre'] = centre(np.isin(code, ids))
    for rg in R['regions']: rg['bbox'] = bbox(code == rg['zone']); rg['centre'] = centre(code == rg['zone'])
for R in royaumes:
    for rg in R['regions']:
        if rg['nom'] == 'Les Archipels': rg['centre'] = [6, 75]      # sur les îles du sud, sinon l'étiquette tombe sur la côte
CH = '.abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
grille = [''.join(CH[v] for v in row) for row in code]

# ---------- lieux ----------
def slug(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')
utilises = set()
for R in royaumes:
    for rg in R['regions']:
        rg['id'] = R['id'] + '-' + slug(re.sub(r"^(Le |La |Les |L')", '', rg['nom']))
        out = []
        for it in rg['items']:
            l = par_nom.get(norm(it['nom']))
            if l is None:   # texte sans lieu sur la carte (ex. « Les marches » de Morne) : reste dans la région
                rg['desc'] += ' ' + it['nom'] + ' : ' + it['texte']; continue
            utilises.add(l['id'])
            nom = it['nom'] if l['nom'] == '?' else l['nom']
            out.append(dict(id=l['id'], nom=nom, etiquette=l['nom'], type=l['type'], x=l['x_pct'], y=l['y_pct'],
                            texte=it['texte'], persos=it['persos']))
        # lieux « dans la ville » : rattachés à la ville au même endroit
        for o in out:
            if o['type'] == 'dans-ville':
                parent = next((p for p in out if p['type'] != 'dans-ville' and abs(p['x'] - o['x']) < .1 and abs(p['y'] - o['y']) < .1), None)
                o['dans'] = parent['id'] if parent else None
        rg['lieux'] = out
        del rg['items']
oublies = [l['id'] for l in lieux if l['id'] not in utilises]
assert not oublies, oublies

data = dict(royaumes=royaumes, grille=grille, largeur=W0, hauteur=H0)
txt = json.dumps(data, ensure_ascii=False, indent=1)
open(SORTIE, 'w', encoding='utf-8').write(
    '// Fichier généré par outils/plateforme/generer_atlas.py : ne pas modifier à la main.\n'
    '// Source : plateforme/sources/atlas-varennes.md et lieux-v6.json et zones-v6.json\n'
    'const ATLAS = ' + txt + ';\n')
print('ok', len(zones) - 1, 'régions,', sum(len(rg['lieux']) for R in royaumes for rg in R['regions']), 'lieux ->', SORTIE)
