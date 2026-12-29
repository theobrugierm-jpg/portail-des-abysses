"""Moteur commun, 1/4 : les couleurs. Un décor est une image d'INDICES (matière + ton), pas de couleurs.
- éclairer ou ombrer = monter ou descendre d'un ton dans la même matière (`eclairer`) : aucune couleur nouvelle, jamais de voile gris ;
- changer d'heure ou de temps = changer la table des couleurs (`table`), sans redessiner ;
- une matière qui brille (feu, lanterne) garde ses couleurs la nuit (`brille`).
Règles et sources : outils/moteur/GUIDE-MOTEUR.md. Demande numpy, et scipy pour `propre`."""
import numpy as np

INDICE = np.uint16                                             # plus de 42 matières (lointains compris) ne tiennent pas dans 8 bits
TONS = 6                                                       # tons par matière, du plus sombre (contour) au reflet
_M1 = np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]])
_M2 = np.array([[.2104542553, .793617785, -.0040720468], [1.9779984951, -2.428592205, .4505937099], [.0259040371, .7827717662, -.808675766]])


def vers_oklab(rvb):
    c = np.asarray(rvb, float) / 255; c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    return np.cbrt(c @ _M1.T) @ _M2.T


def vers_rvb(lab):
    c = ((np.asarray(lab, float) @ np.linalg.inv(_M2).T) ** 3) @ np.linalg.inv(_M1).T; c = np.clip(c, 0, 1)
    return np.uint8(np.round(255 * np.where(c <= .0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - .055)))


# Chaque ambiance : clarté = a + b × clarté ; vivacité × c ; teinte ajoutée dans les ombres puis dans les lumières (axes a, b d'OKLab).
HEURES = {
    'matin':    dict(clarte=(0, 1), vif=1, ombre=(0, 0), lumiere=(0, 0)),
    'couchant': dict(clarte=(-.01, .97), vif=.84, ombre=(.034, -.040), lumiere=(.062, .030)),
    'nuit':     dict(clarte=(.08, .52), vif=.46, ombre=(.006, -.044), lumiere=(-.008, -.052)),
    'pluie':    dict(clarte=(.07, .80), vif=.58, ombre=(-.004, -.020), lumiere=(-.008, -.014)),
}


class Palette:
    """matieres = {'herbe': '16403c 1f5a42 …' (6 tons)}. L'indice 0 est transparent."""
    def __init__(s, matieres, brille=()):
        s.noms = list(matieres); s.rang = {n: i for i, n in enumerate(s.noms)}; s.brille = set(brille)
        s.base = np.array([[[int(c[k:k + 2], 16) for k in (0, 2, 4)] for c in t.split()] for t in matieres.values()], np.uint8)
        assert s.base.shape[1] == TONS, f'{TONS} tons par matière'

    def i(s, nom, ton): return 1 + s.rang[nom] * TONS + int(np.clip(ton, 0, TONS - 1))
    def tons(s, nom, t): return (1 + s.rang[nom] * TONS + np.clip(np.asarray(t), 0, TONS - 1)).astype(INDICE)

    def loin(s, nom, d, ciel):
        """Ajoute « nom~d » : la même matière vue de loin (d = 0 près, 1 fondue dans la couleur du ciel) : moins vive, moins contrastée, teintée."""
        neuf = f'{nom}~{d:g}'
        if neuf in s.rang: return neuf
        lab, c = vers_oklab(s.base[s.rang[nom]]), vers_oklab([int(ciel[k:k + 2], 16) for k in (0, 2, 4)])
        s.rang[neuf] = len(s.noms); s.noms.append(neuf); s.base = np.concatenate([s.base, vers_rvb(lab * (1 - d) + c * d)[None]]); return neuf

    def table(s, heure='matin'):
        """Couleur de chaque indice à cette heure."""
        h = HEURES[heure] if isinstance(heure, str) else heure; lab = vers_oklab(s.base); L = lab[..., :1]; k = np.clip((L - .25) / .55, 0, 1)
        neuf = np.concatenate([h['clarte'][0] + h['clarte'][1] * L, lab[..., 1:] * h['vif'] + (1 - k) * np.array(h['ombre']) + k * np.array(h['lumiere'])], -1)
        for n in s.brille: neuf[s.rang[n]] = lab[s.rang[n]]
        return np.concatenate([np.zeros((1, 3), np.uint8), vers_rvb(neuf).reshape(-1, 3)])


def eclairer(a, crans, bas=0, haut=TONS - 1):
    """Monte (ou descend) chaque pixel de `crans` tons dans SA matière. crans : nombre ou tableau d'entiers."""
    z = a.astype(int) - 1; r, t = z // TONS, z % TONS; crans = np.broadcast_to(crans, a.shape)
    n = np.where(crans == 0, t, np.clip(t + crans, np.minimum(t, bas), np.maximum(t, haut)))
    return np.where(a == 0, 0, 1 + r * TONS + n).astype(INDICE)


def paliers(v, n=3, bord=0):
    """Lumière continue 0..1 → 0..n crans francs. bord : bruit ajouté pour casser le cercle parfait."""
    return np.floor(np.clip(v + bord, 0, .9999) * (n + 1)).astype(int)


def propre(a, mini=3, garder=None):
    """Nettoie les paquets trop petits (moins de `mini` pixels du même indice) : ils prennent l'indice voisin le plus fréquent.
    garder : masque des détails voulus (éclats, fleurs)."""
    from scipy import ndimage as nd
    a = a.copy()
    for _ in range(4):
        petit = np.zeros(a.shape, bool)
        for c in np.unique(a):
            m = a == c; e, n = nd.label(m)
            if n: t = np.bincount(e.ravel()); petit |= m & (t[e] < mini)
        if garder is not None: petit &= ~garder
        if not petit.any(): break
        for y, x in np.argwhere(petit):
            v = a[max(0, y - 1):y + 2, max(0, x - 1):x + 2].ravel(); v = v[v != a[y, x]]
            if len(v): a[y, x] = np.bincount(v).argmax()
    return a
