# Génère plateforme/donnees/atlas.js : royaumes, régions, lieux et zones cliquables de la carte de Varennes.
# Sources : plateforme/sources/atlas-varennes.md (texte de l'atlas validé) et plateforme/sources/lieux-v5.json
# (positions des lieux, sortie de outils/carte/carte_v5.py).
# Les frontières des royaumes reprennent exactement le calcul de carte_v5.py (mêmes graines de bruit) ;
# les régions sont découpées à l'intérieur de chaque royaume (graines placées à la main ci-dessous).
# Usage (depuis la racine du dépôt) : python3 outils/plateforme/generer_atlas.py
import numpy as np, json, re, os, unicodedata

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(RACINE, 'plateforme', 'sources')
SORTIE = os.path.join(RACINE, 'plateforme', 'donnees', 'atlas.js')

# ---------- frontières : copie du début de carte_v5.py ----------
K = 3
W0, H0 = 240, 170
W, H = W0 * K, H0 * K

def vnoise(cell, seed, k=K):
    r = np.random.default_rng(seed); c = cell * k
    gw, gh = int(W // c) + 2, int(H // c) + 2
    g = r.random((gh, gw)); ys, xs = np.mgrid[0:H, 0:W]
    fx, fy = xs / c, ys / c; x0, y0 = fx.astype(int), fy.astype(int); tx, ty = fx - x0, fy - y0
    tx = tx * tx * (3 - 2 * tx); ty = ty * ty * (3 - 2 * ty)
    a = g[y0, x0]; b = g[y0, x0 + 1]; c_ = g[y0 + 1, x0]; d = g[y0 + 1, x0 + 1]
    return a * (1 - tx) * (1 - ty) + b * tx * (1 - ty) + c_ * (1 - tx) * ty + d * tx * ty
def fbm(seed): return vnoise(32, seed) * 0.55 + vnoise(14, seed + 1) * 0.3 + vnoise(6, seed + 2) * 0.15

ys, xs = np.mgrid[0:H, 0:W]
X, Y = xs / K, ys / K
d = np.sqrt(((X - 128) / 108) ** 2 + ((Y - 86) / 76) ** 2)
land = (d + (fbm(11) - 0.5) * 0.55) < 0.93
land &= ~(X < 22 + fbm(12) * 18)
for (ix, iy, r) in [(14, 60, 5), (10, 110, 4), (20, 140, 3)]:
    land |= ((X - ix) ** 2 + (Y - iy) ** 2) < r * r * (0.6 + fbm(13) * 0.8)
rng = np.random.default_rng(5)
for _ in range(34):
    if rng.random() < 0.5: ix, iy = rng.uniform(3, 22), rng.uniform(30, 78)
    else: ix, iy = rng.uniform(4, 26), rng.uniform(104, 136)
    r = rng.uniform(0.9, 2.6)
    land |= ((X - ix) ** 2 + ((Y - iy) * 1.2) ** 2) < r * r * (0.7 + fbm(14) * 0.6)
seeds = {'erigne': (122, 84, 1.15), 'salvene': (38, 90, 0.58), 'ardance': (126, 152, 0.72),
         'lumen': (218, 92, 0.6), 'morne': (124, 8, 0.66)}
n1 = (fbm(21) - 0.5) * 34; n2 = (fbm(22) - 0.5) * 34
keys = list(seeds)
stack = np.stack([np.sqrt((X + n1 - sx) ** 2 + (Y + n2 - sy) ** 2) / wt for (sx, sy, wt) in seeds.values()])
REG = np.array(keys)[stack.argmin(0)]
REG[~land] = 'sea'
REG[land & (X < 27)] = 'salvene'
NORD_SA = (Y < 70 + (fbm(51) - 0.5) * 6)
CEND = (((X - 98) / 22) ** 2 + ((Y - 152) / 12) ** 2 < 1 + (fbm(52) - 0.5) * 0.8)
ECHINE = [(146, 58), (143, 66), (140, 74), (139, 82), (136, 92), (131, 100), (126, 106)]

# ---------- régions ----------
# graines (x, y) dans le repère 240x170 ; le bruit donne des frontières irrégulières
GRAINES = {
    'erigne': {"Les Cimes-Grises": [(112, 44), (150, 46), (66, 40), (84, 42), (172, 44), (190, 50)], "Les Alpages": [(170, 72), (188, 72), (160, 90), (182, 88)],
               "Le Val de l'Orbe": [(104, 66), (88, 62)], "La Forêt de Vervaille": [(80, 96), (70, 84), (96, 104)],
               "Les Monts du Levant": [(118, 118), (136, 118), (160, 116), (180, 112)]},
    'ardance': {"Le Cœur impérial": [(126, 148)], "Les Monts Solaires": [(160, 144)], "Les Marches du Nord": [(114, 130)]},
    'lumen': {"La Cité de Lumen": [(212, 78)], "Les Plaines de Craie": [(200, 108)], "La Côte de l'Aube": [(236, 96)]},
}
m1 = (fbm(61) - 0.5) * 16; m2 = (fbm(62) - 0.5) * 16
ZONE = np.full((H, W), '', dtype=object)
for roy, gr in GRAINES.items():
    noms = list(gr); dist = []
    for nom in noms:
        dist.append(np.min(np.stack([np.sqrt((X + m1 - sx) ** 2 + (Y + m2 - sy) ** 2) for sx, sy in gr[nom]]), 0))
    best = np.array(noms, dtype=object)[np.stack(dist).argmin(0)]
    msk = REG == roy
    ZONE[msk] = best[msk]
# L'Échine : bande le long de la chaîne, au centre d'Erigne
de = np.full((H, W), 1e9)
for (ax, ay), (bx, by) in zip(ECHINE, ECHINE[1:]):
    vx, vy = bx - ax, by - ay; t = np.clip(((X - ax) * vx + (Y - ay) * vy) / (vx * vx + vy * vy), 0, 1)
    de = np.minimum(de, np.hypot(X - ax - t * vx, Y - ay - t * vy))
ZONE[(REG == 'erigne') & (de + (fbm(63) - 0.5) * 6 < 9.5) & (Y > 52)] = "L'Échine"
# Ardance : le Mont Ardent et ses terres cendrées
ZONE[(REG == 'ardance') & CEND] = "Le Mont Ardent"
# Salvène : nord breton, sud méditerranéen, îles
sal = REG == 'salvene'
ZONE[sal & NORD_SA] = "Le Pays des Brumes"; ZONE[sal & ~NORD_SA] = "La Côte Dorée"
# îles = terres non reliées au continent (remplissage depuis le centre)
cont = np.zeros((H, W), bool); pile = [(86 * K, 128 * K)]; cont[pile[0]] = True
while pile:
    y, x = pile.pop()
    for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
        if 0 <= yy < H and 0 <= xx < W and land[yy, xx] and not cont[yy, xx]:
            cont[yy, xx] = True; pile.append((yy, xx))
ZONE[sal & ~cont] = "Les Archipels"
# Morne : la frange sud habitée, le reste sous le Voile
mo = REG == 'morne'
ZONE[mo & (Y + (fbm(64) - 0.5) * 6 >= 27)] = "Les Marches de Morne"; ZONE[mo & (Y + (fbm(64) - 0.5) * 6 < 27)] = "Le Voile"

# ---------- texte de l'atlas ----------
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    s = re.sub(r"\(.*?\)", '', s); s = s.replace('’', "'")
    s = re.sub(r"^(le |la |les |l')", '', s.strip())
    return re.sub(r'[^a-z]', '', s)
def propre(s):
    s = s.replace('’', "'").replace('\\~', '~').strip()
    s = re.sub(r"\s*vers Fort-Veneur 🔒", '', s)
    return s

md = open(os.path.join(SRC, 'atlas-varennes.md'), encoding='utf-8').read().replace('’', "'")
lieux = json.load(open(os.path.join(SRC, 'lieux-v5.json'), encoding='utf-8'))
par_nom = {norm(l['nom']): l for l in lieux}
par_nom[norm('La cité engloutie')] = next(l for l in lieux if l['id'] == 'cite-engloutie')
par_nom[norm("Archipel des Brumes")] = next(l for l in lieux if l['id'] == 'phare-brumes')

ROY_ID = {'Erigne': 'erigne', 'Salvène': 'salvene', "Ardance": 'ardance', 'Lumen': 'lumen', 'Morne': 'morne'}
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
ZK = ZONE[1::K, 1::K]
for R in royaumes:
    for rg in R['regions']:
        rg['zone'] = len(zones); zones.append((R['id'], rg['nom']))
code = np.zeros((H0, W0), int)
for i, (rid, rn) in enumerate(zones[1:], 1):
    code[(ZK == rn) & (REG[1::K, 1::K] == rid)] = i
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
oublies = [l['id'] for l in lieux if l['id'] not in utilises and l['visible']]
assert not oublies, oublies

data = dict(royaumes=royaumes, grille=grille, largeur=W0, hauteur=H0)
txt = json.dumps(data, ensure_ascii=False, indent=1)
open(SORTIE, 'w', encoding='utf-8').write(
    '// Fichier généré par outils/plateforme/generer_atlas.py : ne pas modifier à la main.\n'
    '// Source : plateforme/sources/atlas-varennes.md et lieux-v5.json\n'
    'const ATLAS = ' + txt + ';\n')
print('ok', len(zones) - 1, 'régions,', sum(len(rg['lieux']) for R in royaumes for rg in R['regions']), 'lieux ->', SORTIE)
