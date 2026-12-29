"""La cendre de Lisa (29/12/2026), fabriquée par calcul -> plateforme/sons/cendre.js. Aucun droit à demander.
cendre-court   : la cendre file au sol, un froissement de sable fin et quelques braises qui craquent ;
cendre-tend    : le fil se raidit, les craquements se serrent ;
cendre-retombe : elle retombe, à peine un souffle qui s'éteint.
Usage : python3 outils/sons/cendre.py     (demande numpy, scipy et ffmpeg)"""
from sons import *
def crepite(s, instants, force):
    for d in instants:
        g = grain(rd.uniform(.004, .022), rd.uniform(900, 2400), rd.uniform(4000, 8500), .0004) * force * min(1, .25 + rd.pareto(2.5) * .4); k = int(max(0, d) * F); m = min(len(g), len(s) - k)
        if m > 0: s[k:k + m] += g[:m]
    return s
def sable(d, forme, bas=900, haut=5200):
    """Des milliers de grains, pas un souffle lisse : le bruit est haché très fin."""
    t = temps(d); e = np.interp(t / d, *forme); return .16 * bruit(len(t), bas, haut, -.4) * e * (.35 + .65 * np.clip(bruit(len(t), 18, 70), 0, 2.5))
E = {'cendre-court': crepite(sable(1.7, ((0, .12, .6, 1), (0, 1, .7, 0))), rd.uniform(.05, 1.6, 26), .55),
     'cendre-tend': crepite(sable(1.5, ((0, .3, .7, 1), (0, .5, .8, 0)), 500, 3200), 1.4 * rd.random(34) ** .7, .7),
     'cendre-retombe': crepite(sable(2.2, ((0, .1, .4, 1), (0, 1, .45, 0)), 700, 3800), 1.8 * rd.random(9) ** 1.6, .3)}
E = {k: mp3(s, '64k', .7) for k, s in E.items()}
open(os.path.join(SORTIE, 'cendre.js'), 'w').write('SONS.recu(' + json.dumps(E, indent=0) + ');\n')
for k, v in E.items(): print(k, len(base64.b64decode(v)) // 1024, 'Ko')
