"""Le duel de Lisa et Samson en trois temps, écrit à part de la partition : arc contre épée, corps à corps, lame verte contre lame de feu.
Chaque choc est calculé (`choc`) pour que les armes se touchent ; les effets lisent les listes COUPS, FLECHES, TRAITS, VAGUES et POUSSIERE."""
from partition import *
import partition as Q

D1A, D2A, D3A = dec(18599), dec(26299), dec(46249); F1A, F2A, F3A = dec(18700), dec(26450), REG      # début et fin de chaque temps
FENETRES = [(D1A, F1A), (D2A, F2A), (D3A, F3A)]
COUPS, FLECHES, TRAITS, VAGUES, POUSSIERE, ARRETS, RALENTIS, SECOUSSES, ECARTS = [], [], [], [], [], [], [], [], []
RELEVE = D2A + 7500
S, L = Q.S, Q.L; P_ = dict(yeux='plisse'); G_ = dict(yeux='grand')
COURSE_S, GARDE_S, PAS_S, HAUTE_S = ([f'{n}{i}' for i in range(4)] for n in ('court', 'garde', 'pas', 'haute')); COURSE_L = [f'court{i}' for i in range(6)]; VOLE_L = [f'debout{i}' for i in range(4)]; LAME_L = ['lame0', 'lame1', 'lame2', 'lame1']
# traînées de lame, corps tourné vers son côté habituel : décalage, rayon, angles de départ et d'arrivée, épaisseur
TAILLES = dict(taille0=(-2, -44, 46, -.30, -2.95, 11), leve0=(-4, -28, 46, -3.88, -2.55, 10), hori1=(-8, -34, 56, .2, 3.05, 13), fend1=(-8, -36, 54, -.9, -3.75, 13), arc1=(-8, -30, 56, 1.6, 4., 13), d1=(-4, -34, 44, 2.2, 3.9, 9), d2=(-4, -36, 46, -1.3, -3.6, 10), d3=(-4, -32, 48, .4, 3.3, 10), abat=(0, -44, 46, -1., -3.1, 11), enlair=(-2, -44, 46, -.5, -3.2, 11),
               ltaille=(4, -30, 52, -2.3, .15, 10), lleve=(2, -26, 52, 2.5, -.7, 10), lvrille0=(2, -26, 50, 3.6, .02, 9), lvole=(2, -28, 50, -2.5, -.25, 10), fauche1=(4, -10, 42, 2.9, .1, 6), pare0=(2, -26, 34, -2.4, -.5, 5))


def touche(nom, d):
    """Point de contact chez Lisa : à d px de la main sur la lame verte, ou décalage (x, y) depuis la main sur le bois de l'arc."""
    l = nom[0] == 'l'; r = T.lisa(nom, 4 if l else 3, None, 0, 40 if l else 0, 1)[1]; x, y = r['main'][0] - T.CX_L, r['main'][1] - T.SOL_L
    if isinstance(d, tuple): return x + d[0], y + d[1]
    a = math.radians(r['lame']); return x + d * math.cos(a), y + d * math.sin(a)


def trait(t, qui, nom, m=False, z=0):
    if nom in TAILLES: TRAITS.append((t, qui, *TAILLES[nom], m, z))


def choc(t, nl, d, ns, xl, cote=1, z=0, zs=None, f=1., stop=70, te='A', tl=True, ts=True):
    """Lisa en xl, Samson placé pour que sa lame passe au point touché. cote = 1 : Lisa à gauche. Rend la place de Samson."""
    zs = z if zs is None else zs; px, py = touche(nl, d); k, e = croiser((0, py - z + zs), ns); X = round(xl + cote * px); xs = round(X - cote * lame_s(ns, k)[0]); ECARTS.append((round(t), nl, ns, round(e, 1)))
    COUPS.append((t, X, SOL + py - z + e / 2, f, -1.9 if cote > 0 else -1.2, te)); ARRETS.append((t, stop)); SECOUSSES.append((t, .38 * f, (-cote, .5)))
    if ts: trait(t, 'S', ns, cote < 0, zs)
    if tl: trait(t, 'L', nl, cote < 0, z)
    return xs


def vol(R, t0, t1, x0, x1, h, poses, z0=0, z1=0, **o):
    """Un saut : même parabole du départ à l'arrivée, plusieurs poses en chemin [(instant, pose)]."""
    F = lambda t: (lambda u: (x0 + (x1 - x0) * u, z0 + (z1 - z0) * u + 4 * h * u * (1 - u)))((t - t0) / (t1 - t0))
    for i, (t, p) in enumerate(poses):
        b = poses[i + 1][0] if i + 1 < len(poses) else t1; (xa, za), (xb, zb) = F(t), F(b); R(t, p, xa, xb, z=za, vz=zb, d=b - t, lin=True, saut=h * ((b - t) / (t1 - t0)) ** 2, **{'fondu': 70, **o})


def roue(t, x0, x1, d=360, h=24):
    """Lisa part en arrière sur les mains."""
    e = d / 4; vol(L, t, t + d, x0, x1, h, [(t + i * e, f'roue{i}') for i in range(4)], expr='plisse', fondu=60); POUSSIERE.extend([(t, x0 + 6, 1, .9), (t + d, x1 - 4, -1, 1.1)])


def tir(t, xl, cote=1, pose='tirl', vers=None, but=None, fin='ricoche', z=0, vol_=90, **o):
    """Décoche à t ; la flèche arrive à t + vol_. vers = (x de Samson, sa pose, k sur la lame) ou but = (x, y)."""
    px, py = touche(pose, (4, 0)); a = xl + cote * px, SOL + py - z
    if vers: x, n, k = vers; dx, dy = lame_s(n, k); b = x + cote * dx, SOL + dy; trait(t + vol_, 'S', n, cote < 0); COUPS.append((t + vol_, *b, .62, -.8 if cote > 0 else -2.3, 'A')); ARRETS.append((t + vol_, 40)); SECOUSSES.append((t + vol_, .25, (cote, 0)))
    else: b = but
    FLECHES.append((t, t + vol_, *a, *b, fin)); L(t, pose, xl, z=z, m=cote < 0, expr='plisse', **o)


def duel_arc():
    """1er temps, côté Samson (Lisa : lisa_arc)."""
    t = D1A; x = XS6 - 36
    S(t + 60, 'haute0', x, **P_)(t + 160, COURSE_S, x, x - 62, d=360, p=75, lin=True, **P_)(t + 520, 'fend0', x - 62, x - 74, d=80, **P_)(t + 600, 'fend1', x - 76, **P_); trait(t + 600, 'S', 'fend1'); SECOUSSES.append((t + 600, .5, (0, 1))); COUPS.append((t + 600, x - 76 - 52, SOL - 3, .8, -1.7, 'T'))
    S(t + 720, COURSE_S, x - 76, x - 100, d=150, p=70, lin=True, **P_)(t + 870, 'bas0', x - 100, x - 108, d=50, **P_)(t + 920, 'leve0', x - 108, **P_)(t + 1050, 'leve1', **P_); trait(t + 920, 'S', 'leve0')
    xa = 190; S(t + 1180, GARDE_S, x - 108, xa, d=100, **P_)(t + 1300, 'd1a', xa, **P_)(t + 1400, 'd1', xa, xa + 8, **P_)(t + 1560, COURSE_S, xa + 8, 170, d=330, p=75, lin=True, **P_)(t + 1890, 'suit', 170, **G_)(t + 2060, 'toit', 170, m=True, **G_)(t + 2250, 'toit1', 170, 166, m=True, d=160, **P_)(t + 2480, 'toit', 166, m=True, **P_)
    S(t + 2620, GARDE_S, 166, 172, d=200, m=True, p=130, **P_)(t + 2850, 'd1a', 172, m=True, **P_)(t + 2930, 'd1', 172, 178, m=True, **P_)(t + 3010, 'd2a', 178, m=True, **P_)(t + 3080, 'd2', 178, 186, m=True, **P_)(t + 3160, 'hori0', 186, m=True, **P_)(t + 3230, 'hori1', 190, 196, m=True, **P_)
    S(t + 3370, COURSE_S, 196, 246, d=250, p=70, lin=True, m=True, **P_)(t + 3620, 'hori0', 246, 250, d=90, m=True, **P_)(t + 3710, 'hori1', 252, m=True, **P_)(t + 3850, 'hori2', 252, m=True, **G_)(t + 4060, 'tour0', 252, **G_)(t + 4170, 'garde0', 252, **P_); trait(t + 3710, 'S', 'hori1', True)
    S(t + 4400, 'esquive', 252, 262, d=140, **G_)(t + 4600, COURSE_S, 262, 238, d=210, p=70, lin=True, **P_)(t + 4820, 'd3a', 238, **P_)(t + 4890, 'd3', 238, 230, d=80, **P_)
    xc = choc(t + 5400, 'pare1', (3, -4), 'taille0', 148, f=1.25, stop=130); vol(S, t + 5010, t + 5400, 230, xc, 30, [(t + 5010, 'bondit'), (t + 5340, 'fend0')], **P_)
    S(t + 5400, 'taille0', xc, xc - 9, d=520, lin=True, **P_); S(t + 5960, 'recul', xc - 9, xc + 50, d=300, **G_)(t + 6330, 'souffle0', xc + 50, **G_)(t + 6500, GARDE_S, xc + 50, p=130, **P_)
    q = xc + 50; S(t + 6700, 'd1a', q, **P_)(t + 6790, 'd1', q, q + 6, **P_)(t + 6860, 'd2a', q + 6, **P_)(t + 6930, 'd2', q + 6, q + 12, **P_)(t + 7120, GARDE_S, q + 12, p=140, **P_)(t + 7560, 'toit', q + 12, **G_)
    y = q + 12; Q._PLUIE = y                                               # la pluie : trois traits parés, trois plantés autour de lui
    for i, (dt, n, k) in enumerate(((8250, 'toit1', 10), (8480, 'pare1', 22), (8690, 'toit1', 18))):
        dx, dy = lame_s(n, k); FLECHES.append((t + dt - 150, t + dt, y - 2 * i + dx - 46, -20, y - 2 * i + dx, SOL + dy, 'ricoche')); COUPS.append((t + dt, y - 2 * i + dx, SOL + dy, .75, -1.6, 'A')); ARRETS.append((t + dt, 40)); SECOUSSES.append((t + dt, .3, (0, 1))); S(t + dt - 90, 'toit', y - 2 * i, **P_)(t + dt, n, y - 2 * i, **P_)
    for dt, dx in ((8160, -58), (8390, 34), (8600, -34)): FLECHES.append((t + dt - 160, t + dt, y + dx - 48, -20, y + dx, SOL + 4, 'plante')); POUSSIERE.append((t + dt, y + dx, 1, .6))
    vol(S, t + 9010, t + 9400, y - 4, y + 22, 36, [(t + 9010, 'bondit')], **G_); S(t + 9400, 'plat1', y + 22, y + 30, d=160, **P_)(t + 9640, GARDE_S, y + 30, p=130, **P_)(t + 10250, PAS_S[::-1], y + 30, x, d=700, p=130, lin=True, **P_)(t + 10990, 'incline', x, **P_)(t + 11400, HAUTE_S, x, p=170, **P_)
    POUSSIERE.extend([(t + 9010, y, 1, 1.), (t + 9400, y + 26, 1, 1.2)])
    POUSSIERE.extend([(t + 200, x + 14, 1, 1.1), (t + 340, x - 20, 1, .9), (t + 1580, xa + 20, 1, 1.), (t + 3390, 184, -1, 1.1), (t + 3500, 212, -1, .9), (t + 4620, 276, 1, 1.), (t + 5030, 244, 1, 1.3), (t + 5410, xc + 18, 1, 1.4), (t + 5420, 136, -1, 1.3), (t + 5970, xc + 10, 1, 1.4), (t + 6060, xc + 34, 1, 1.4), (t + 6160, xc + 50, 1, 1.2)]); Q._XC1 = xc


def lisa_arc():
    t = D1A; xc = Q._XC1; q = xc + 50
    L(t + 60, 'hop0', XL, expr='plisse'); roue(t + 210, XL, 152); L(t + 572, 'hop0', 152, expr='plisse'); roue(t + 660, 152, 98); L(t + 1022, 'atterrit', 98)(t + 1150, 'vise0', 98, expr='plisse'); tir(t + 1310, 98, vers=(190, 'd1', 16)); L(t + 1480, 'hop0', 98, expr='plisse')
    vol(L, t + 1640, t + 2640, 98, 306, 96, [(t + 1640, 'saute1'), (t + 1860, 'salto0'), (t + 1990, 'envers'), (t + 2170, 'enversl'), (t + 2330, 'salto2'), (t + 2470, 'saute1')], expr='plisse'); RALENTIS.append((t + 1990, t + 2240, .5))
    u = .53; xl, z = 98 + 208 * u, 96 * 4 * u * (1 - u); px, py = touche('enversl', (0, 0)); dx, dy = lame_s('toit1', 14); FLECHES.append((t + 2170, t + 2250, xl + px, SOL + py - z, 170 - dx, SOL + dy, 'ricoche')); COUPS.append((t + 2250, 170 - dx, SOL + dy, .9, -1.6, 'A')); ARRETS.append((t + 2250, 90)); SECOUSSES.append((t + 2250, .4, (0, 1)))
    L(t + 2640, 'atterrit', 306, m=True)(t + 2760, 'vise0', 306, m=True, expr='plisse'); POUSSIERE.extend([(t + 1640, 92, -1, 1.2), (t + 2640, 312, 1, 1.3), (t + 2650, 298, -1, 1.1)])
    for i, (n, x, k, f) in enumerate((('d1', 172, 16, 'ricoche'), ('d2', 178, 14, 'ricoche'), ('hori1', 190, 14, 'coupe'))): tir(t + 2840 + 150 * i, 306, -1, vers=(x, n, k), fin=f); L(t + 2920 + 150 * i, 'vise0', 306, m=True, expr='plisse')
    L(t + 3400, VOLE_L, 306, m=True, p=90, expr='grand')(t + 3570, 'plonge', 306, 296, d=80, m=True, expr='plisse')(t + 3650, 'glisse', 296, 160, d=440, m=True, lin=True, expr='plisse')(t + 4090, 'freine', 160, 148, d=130)(t + 4230, 'vise0', 148, expr='plisse')
    for i in range(6): POUSSIERE.append((t + 3660 + 70 * i, 292 - 21 * i, 1, 1.))
    tir(t + 4350, 148, but=(420, SOL - 36), fin='passe', vol_=170); L(t + 4470, 'vise0', 148, expr='plisse'); tir(t + 4800, 148, vers=(238, 'd3', 16)); L(t + 5000, 'garde0', 148, expr='grand')(t + 5240, 'pare0', 148, expr='plisse')
    L(t + 5400, 'pare1', 148, 139, d=520, lin=True, expr='plisse')(t + 5880, 'pied0', 139, xc - 48, d=80, expr='plisse')(t + 5960, 'pied1', xc - 45, expr='plisse'); COUPS.append((t + 5960, xc - 16, SOL - 24, .7, -.5, 'B')); ARRETS.append((t + 5960, 90)); SECOUSSES.append((t + 5960, .4, (1, 0)))
    a = xc - 45; roue(t + 6110, a, a - 58); L(t + 6480, 'atterrit', a - 58)(t + 6570, 'vise0', a - 58, expr='plisse'); tir(t + 6700, a - 58, vers=(q, 'd1', 16)); L(t + 6770, 'vise0', a - 58, expr='plisse'); tir(t + 6840, a - 58, vers=(q + 6, 'd2', 14)); b = a - 58; y = Q._PLUIE
    for i in range(3): L(t + 7030 + 190 * i, 'ciel0', b, expr='plisse', fondu=70)(t + 7130 + 190 * i, 'ciel1', b, expr='plisse'); [FLECHES.append((t + 7130 + 190 * i + 40 * k, t + 7390 + 190 * i + 40 * k, b + 20, SOL - 50, b + 118 + 12 * k, -24, 'passe')) for k in (0, 1)]
    L(t + 7720, 'freine', b, expr='plisse')(t + 7900, COURSE_L, b, y - 74, d=900, p=70, lin=True, expr='plisse')(t + 8800, 'plonge', y - 74, y - 64, d=80, expr='plisse')(t + 8880, 'fauche0', y - 64, y - 52, d=120, expr='plisse')(t + 9030, 'fauche1', y - 46, expr='plisse'); trait(t + 9030, 'L', 'fauche1'); roue(t + 9330, y - 46, y - 104)
    L(t + 9700, 'atterrit', y - 104)(t + 9860, VOLE_L, y - 104, p=130)(t + 10150, COURSE_L, y - 104, XL - 14, d=max(260, abs(XL - 14 - y + 104) * 7), p=76, lin=True)(t + 10800, 'freine', XL - 14, XL, d=180)(t + 11000, ['garde0', 'garde1'], XL, p=220, expr='plisse')


def duel_corps():
    """2e temps, les deux rôles s'écrivent ensemble ; ceux de Lisa attendent leur tour."""
    t = D2A; l = Q.FILE2 = []; A = lambda *a, **k: l.append((L, a, k)); x0, x = XS_3 + 8, XL3; V = lambda *a, **k: l.append((vol, a, k)); R = lambda *a, **k: l.append((roue, a, k)); F = lambda *a, **k: l.append((tir, a, k))
    s = x + 54; S(t + 60, COURSE_S, x0, s + 6, d=230, p=70, lin=True, **P_)(t + 300, 'hori0', s + 6, s, d=130, **P_)(t + 430, 'hori1', s, **P_)(t + 560, 'bas0', s, **P_)(t + 800, 'd2', s - 4, **P_)(t + 940, 'suit', s - 4, **G_); trait(t + 430, 'S', 'hori1'); trait(t + 800, 'S', 'd2')
    A(t + 330, 'cambre', x, expr='grand'); A(t + 560, 'hop0', x); V(L, t + 630, t + 1010, x, x + 2, 34, [(t + 630 + 95 * i, ('vrille0', 'vrille1')[i % 2]) for i in range(4)])
    A(t + 1010, 'pied0', x + 2, s - 38, d=90, expr='plisse'); A(t + 1100, 'pied1', s - 36, expr='plisse'); COUPS.append((t + 1100, s - 7, SOL - 24, .7, -.5, 'B')); ARRETS.append((t + 1100, 80)); SECOUSSES.append((t + 1100, .35, (1, 0))); s1 = s + 24; S(t + 1100, 'recul', s - 4, s1, d=240, **G_); x = s - 40; A(t + 1260, ['garde0', 'garde1'], x, p=150, expr='plisse')
    S(t + 1400, COURSE_S, s1, s1 - 4, d=110, p=60, **P_)
    for i, (dt, nl, d, prep, ns, rec) in enumerate(((1650, 'pare0', (0, -1), 'haut0', 'taille0', 0), (1960, 'pare0', (16, -10), 'bas0', 'leve0', 8), (2260, 'pareb', (1, -2), 'haut0', 'd2', 16))):
        xl = x - rec; xs = choc(t + dt, nl, d, ns, xl, f=.95, stop=80, tl=False); S(t + dt - 130, prep, None, xs, d=130, **P_)(t + dt, ns, xs, **P_); A(t + dt - 60, nl, xl, expr='plisse'); A(t + dt + 90, 'vrille0' if i == 1 else 'garde0', xl, xl - 8, d=120, expr='plisse')
    A(t + 2470, 'fauche0', xl - 4, xs - 52, d=130, expr='plisse'); A(t + 2610, 'fauche1', xs - 48, expr='plisse'); trait(t + 2610, 'L', 'fauche1'); xa = xs + 22; vol(S, t + 2540, t + 2960, xs, xa, 44, [(t + 2540, 'bondit'), (t + 2890, 'fend0')], **P_)
    xr = xs - 48; R(t + 2740, xr, xr - 58, 340, 26); S(t + 2960, 'fend1', xa, **P_); trait(t + 2960, 'S', 'fend1'); COUPS.append((t + 2960, xa - 51, SOL - 3, 1.3, -1.7, 'T')); ARRETS.append((t + 2960, 110)); SECOUSSES.append((t + 2960, .7, (0, 1)))
    # debout sur sa lame
    kx, ky = lame_s('fend1', 27); xp, zp = xa + kx - 5, round(-ky + 2); A(t + 3085, 'hop0', xr - 58, expr='plisse'); V(L, t + 3180, t + 3420, xr - 58, xp, 30, [(t + 3180, 'saute1'), (t + 3330, 'hop1')], z1=zp); A(t + 3420, ['perche0', 'perche1'], xp, z=zp, p=240); S(t + 3420, 'fend1', xa, **G_); Q._PERCHE = t + 3420
    A(t + 3920, 'hop0', xp, z=zp, expr='plisse'); xe = xa + 72; ta, tb = t + 4010, t + 4860; V(L, ta, tb, xp, xe, 84, [(ta, 'saute1'), (ta + 180, 'salto0'), (ta + 300, 'envers'), (ta + 480, 'enversl'), (ta + 620, 'salto2'), (ta + 740, 'saute1')], z0=zp, expr='plisse'); RALENTIS.append((ta + 300, ta + 560, .5))
    u = 480 / 850; xl, z = xp + (xe - xp) * u, zp * (1 - u) + 84 * 4 * u * (1 - u); px, py = touche('enversl', (0, 0)); dx, dy = lame_s('toit1', 12); FLECHES.append((ta + 480, ta + 560, xl + px, SOL + py - z, xa - dx, SOL + dy, 'ricoche')); COUPS.append((ta + 560, xa - dx, SOL + dy, .9, -1.6, 'A')); ARRETS.append((ta + 560, 90)); SECOUSSES.append((ta + 560, .4, (0, 1)))
    S(ta + 80, 'suit', xa, **G_)(ta + 300, 'toit', xa, m=True, **G_)(ta + 560, 'toit1', xa, m=True, **P_)(ta + 800, 'toit', xa, m=True, **P_)(t + 4960, GARDE_S, xa, m=True, p=130, **P_); A(t + 4860, 'atterrit', xe, m=True); A(t + 5020, ['garde0', 'garde1'], xe, m=True, p=150, expr='plisse')
    # elle mène : trois coups de bois, puis il l'envoie rouler
    xl = xe - 6
    for i, (dt, prep, nl, d, ps, ns, av) in enumerate(((5360, 'fauche0', 'fauche1', (4, -6), 'haut0', 'fend1', 0), (5680, 'vrille0', 'pare0', (6, -4), 'bas0', 'd3', 8), (5990, 'vrille1', 'pare0', (0, -1), 'haut0', 'taille0', 14))):
        X = xl - av; xs = choc(t + dt, nl, d, ns, X, -1, f=1., stop=80); A(t + dt - 150, prep, None, X + 3, d=150, m=True, expr='plisse'); A(t + dt, nl, X, m=True, expr='plisse'); S(t + dt - 120, ps, None, xs, d=120, m=True, **P_)(t + dt, ns, xs, m=True, **P_)
    xs = choc(t + 6500, 'pare1', (6, -9), 'hori1', X, -1, f=1.6, stop=170, tl=False); A(t + 6220, 'garde0', X, m=True, expr='grand'); A(t + 6440, 'pare1', X, m=True, expr='plisse'); S(t + 6180, 'garde0', None, m=True, **P_)(t + 6290, 'hori0', None, xs, d=200, m=True, **P_)(t + 6500, 'hori1', xs, m=True, **P_)(t + 6680, 'hori2', xs, m=True, **G_)
    xt = X + 88; V(L, t + 6560, t + 7000, X, xt - 10, 30, [(t + 6560, 'vole')], m=True, expr='ferme'); A(t + 7000, 'terre0', xt - 10, xt, d=280, m=True, expr='ferme'); A(t + 7300, ['terre0', 'terre1'], xt, m=True, p=420, expr='clos'); SECOUSSES.append((t + 7000, .45, (0, 1)))
    for i in range(5): POUSSIERE.append((t + 7000 + 45 * i, xt - 14 + 6 * i, (1, -1)[i % 2], 1.4))
    # « Relève-toi. »
    S(t + 6960, 'suit', xs, m=True, **P_)(t + 7180, PAS_S[::-1], xs, xs - 14, d=300, p=150, m=True)(t + 7480, ['nom0', 'nom1'], xs - 14, p=320, m=True)(RELEVE + 1250, 'baisse0', xs - 14, m=True)(t + 9150, 'horizon0', xs - 14, m=True)(t + 9400, HAUTE_S, xs - 14, m=True, p=140, **P_); xs -= 14
    A(RELEVE + 350, ['terre0', 'terre1'], xt, m=True, p=420, expr='grand'); A(RELEVE + 1300, 'atterrit', xt, m=True); A(RELEVE + 1650, 'hoche', xt, m=True, expr='clos'); A(RELEVE + 1950, ['garde0', 'garde1'], xt, m=True, p=140, expr='plisse')
    # le dernier échange
    A(t + 9640, COURSE_L, xt, xt - 34, d=230, m=True, p=60, lin=True); F(t + 9880, xt - 34, -1, vers=(xs, 'd3', 16)); S(t + 9890, 'd3a', xs, m=True, **P_)(t + 9970, 'd3', xs, xs - 3, m=True, **P_); A(t + 9980, COURSE_L, xt - 34, xs + 52, d=220, m=True, p=55, lin=True); trait(t + 9970, 'S', 'd3', True); xl = xs + 46
    for i, (dt, prep, nl, d, ps, ns, av) in enumerate(((10280, 'vrille0', 'pare0', (0, -1), 'haut0', 'taille0', 0), (10540, 'fauche0', 'pareb', (1, -2), 'haut0', 'd2', 8), (10800, 'vrille1', 'pare0', (16, -10), 'bas0', 'leve0', 14), (11040, 'vrille0', 'pare0', (6, -4), 'hori0', 'd3', 22))):
        X = xl - av; xs = choc(t + dt, nl, d, ns, X, -1, f=1.05, stop=60); A(t + dt - 110, prep, None, X + 3, d=110, m=True, expr='plisse'); A(t + dt, nl, X, m=True, expr='plisse'); S(t + dt - 100, ps, None, xs, d=100, m=True, **P_)(t + dt, ns, xs, m=True, **P_)
    # sous la lame, volte-face, le bois sous la garde, le pied au plastron
    S(t + 11190, 'hori0', xs, m=True, **P_)(t + 11310, 'hori1', xs + 2, m=True, **P_)(t + 11440, 'hori2', xs + 2, m=True, **G_)(t + 11570, 'tour0', xs + 2, **G_); trait(t + 11310, 'S', 'hori1', True); g = xs - 62; A(t + 11200, 'plonge', X, X - 8, d=60, m=True, expr='plisse'); A(t + 11260, 'glisse', X - 8, g, d=290, m=True, lin=True, expr='plisse'); A(t + 11550, 'freine', g, g - 5, d=90)
    for i in range(5): POUSSIERE.append((t + 11270 + 55 * i, X - 10 - (X - g) * i / 5, 1, 1.))
    xs += 2; S(t + 11680, 'garde0', xs, **G_); xl = xs - 50; xb = choc(t + 11900, 'pare0', (10, -7), 'pare1', xl, f=1.1, stop=70, ts=False); A(t + 11720, 'fauche0', g - 5, xl - 4, d=170, expr='plisse'); A(t + 11900, 'pare0', xl, expr='plisse'); S(t + 11840, 'pare1', xs, xb, d=60, **G_)
    A(t + 12050, 'pied0', xl, xb - 38, d=70, expr='plisse'); A(t + 12130, 'pied1', xb - 36, expr='plisse'); COUPS.append((t + 12130, xb - 7, SOL - 24, .9, -.5, 'B')); ARRETS.append((t + 12130, 120)); SECOUSSES.append((t + 12130, .5, (1, 0))); xf = xb + 40
    S(t + 12130, 'recul', xb, xf - 6, d=260, **G_)(t + 12400, ['plat1', 'plat2'], xf - 6, xf, d=150, p=120, **G_)(t + 13180, 'incline', xf, yeux='clos')(t + 13560, GARDE_S, xf, x0, d=400, p=130, **P_)
    A(t + 12290, 'vise0', xb - 36, xb - 32, d=100, expr='plisse'); A(t + 12400, 'bande', xb - 32, expr='plisse'); A(t + 12830, 'bande', xb - 32, expr='doux'); A(t + 13020, 'debout0', xb - 32, expr='doux'); A(t + 13500, 'hop0', xb - 32); V(L, t + 13580, t + 13860, xb - 32, XL3, 16, [(t + 13580, 'hop1')]); A(t + 13860, ['garde0', 'garde1'], XL3, p=150, expr='plisse')
    for d, c in ((t + 1110, 1), (t + 12140, 1), (t + 12240, 1)): POUSSIERE.append((d, s + 10 if d < t + 9000 else xb + 14, c, 1.3))
    POUSSIERE.extend([(t + 80, x0 + 14, 1, 1.), (t + 4010, xp, -1, .8), (t + 4860, xe + 5, 1, 1.2), (t + 4870, xe - 7, -1, 1.), (t + 9650, xt + 8, 1, 1.1), (t + 9800, xt - 14, 1, 1.)])


def lisa_corps(file=None):
    """Joue la file préparée par duel_corps (ou duel_lames), dans l'ordre des instants."""
    for f, a, k in file or Q.FILE2: f(*a, **k)


def duel_lames():
    """3e temps : elle a sa lame, il a son feu."""
    t = D3A; l = Q.FILE3 = []; o4 = dict(f=4, expr='plisse'); A = lambda *a, **k: l.append((L, a, {'f': 4, 'expr': 'plisse', **k})); V = lambda *a, **k: l.append((vol, (L, *a), {'f': 4, 'expr': 'plisse', **k}))
    S(t + 60, HAUTE_S, XSF, p=120, **P_); A(t + 120, 'lhaut', XLF)
    def serie(liste, cote=1):
        """Suite de chocs : (délai, préparation, pose et point de Lisa, préparation et pose de Samson, place de Lisa, force)."""
        for i, (dt, pl, nl, d, ps, ns, xl, f) in enumerate(liste):
            xs = choc(t + dt, nl, d, ns, xl, cote, f=f, stop=50 if f < 1.3 else 130, te='M'); av = min(120, dt - liste[i - 1][0] - 90) if i else 90; A(t + dt - av, pl, None, xl - 3 * cote, d=av, m=cote < 0); A(t + dt, nl, xl, m=cote < 0); S(t + dt - av, ps, None, xs + 3 * cote, d=av, m=cote < 0, **P_)(t + dt, ns, xs, m=cote < 0, **P_)
        return xs
    S(t + 380, COURSE_S, XSF, 356, d=230, p=60, lin=True, **P_); A(t + 400, 'rue', XLF, 244, d=210, lin=True)
    xs = serie([(700, 'lhaut', 'ltaille', 22, 'haut0', 'd2', 258, 1.4), (990, 'lbas', 'lleve', 14, 'hori0', 'hori1', 264, 1.1), (1230, 'lbas', 'lvrille0', 20, 'bas0', 'taille0', 260, 1.), (1460, 'lhaut', 'lpare', 24, 'haut0', 'abat', 254, 1.1)])
    # lames engagées
    xs = choc(t + 1740, 'lverrou', 20, 'verrou0', 258, f=1.4, stop=110, te='M', tl=False); A(t + 1640, 'lhaut', None, 256, d=90); A(t + 1740, ['lverrou', 'lverrou1'], 258, p=70); S(t + 1640, 'haut0', None, xs + 3, d=90, **P_)(t + 1740, ['verrou0', 'verrou1'], xs, p=70, **P_); Q.VERROU = (t + 1740, t + 2560, 0, 0); X, Y = COUPS[-1][1:3]; Q.VERROU = (t + 1740, t + 2560, X, Y)
    COUPS.append((t + 2560, X, Y, 1.7, -1.57, 'M')); SECOUSSES.append((t + 2560, .8, (0, 1))); S(t + 2560, 'recul', xs, 380, d=380, **G_)(t + 2960, 'garde0', 380, **P_); V(t + 2560, t + 3000, 258, 208, 34, [(t + 2560, 'lsalto2'), (t + 2670, 'lsalto1'), (t + 2780, 'lsalto0'), (t + 2890, 'lvole')]); A(t + 3000, 'lpare', 208)
    # vague de feu, croissant vert
    S(t + 3080, 'bas0', 380, 374, d=170, **P_)(t + 3260, 'leve0', 372, **P_)(t + 3420, 'leve1', 372, **P_); trait(t + 3260, 'S', 'leve0'); SECOUSSES.append((t + 3260, .5, (-1, 0))); VAGUES.append((t + 3270, t + 3780, 330, 70, 0, 0, 'F'))
    V(t + 3330, t + 4060, 208, 216, 66, [(t + 3330, 'lvrille0'), (t + 3430, 'lvrille1'), (t + 3530, 'lhautv'), (t + 3680, 'lvole'), (t + 3860, 'lplonge')]); trait(t + 3680, 'L', 'lvole', False, 66); kx, ky = lame_s('hori1', 14); VAGUES.append((t + 3690, t + 3930, 258, 372 + kx, 92, -ky, 'V'))
    S(t + 3760, 'hori0', 372, **P_)(t + 3930, 'hori1', 372, 380, d=160, **P_)(t + 4110, 'hori2', 380, **P_); trait(t + 3930, 'S', 'hori1'); COUPS.append((t + 3930, 372 + kx, SOL + ky, 1.3, -2.4, 'V')); ARRETS.append((t + 3930, 90)); SECOUSSES.append((t + 3930, .5, (1, 0))); A(t + 4060, 'lbas', 216)
    # le croisement
    S(t + 4280, 'estoc0', 380, 386, d=300, **P_)(t + 4640, 'rue', 386, 212, d=130, lin=True, **P_)(t + 4770, 'hori2', 212, 200, d=300, **P_)(t + 5250, 'crispe0', 200, yeux='clos')(t + 5480, 'garde0', 200, m=True, **P_); A(t + 4640, 'rue', 216, 386, d=130, lin=True); A(t + 4770, 'ltaille', 386, 398, d=300); A(t + 5300, 'lpare', 398, expr='ferme'); A(t + 5500, 'lpare', 398, m=True)
    COUPS.append((t + 4705, XC, SOL - 34, 1.5, -1.57, 'M')); ARRETS.append((t + 4705, 100)); SECOUSSES.append((t + 4705, .7, (1, .4))); RALENTIS.append((t + 4640, t + 4770, .6)); Q.CROISE = t + 4705
    # dans les airs : trois chocs, puis ils se croisent en retombant
    xs = [choc(t + dt, nl, d, ns, X, -1, z=zl, zs=zs, f=f, stop=60, te='M') for dt, nl, d, ns, X, zl, zs, f in ((6080, 'lvole', 22, 'enlair', 340, 48, 38, 1.2), (6340, 'lleve', 16, 'enlair', 338, 54, 48, 1.1), (6600, 'lvole', 22, 'enlair', 334, 52, 42, 1.5))]
    S(t + 5640, COURSE_S, 200, 226, d=130, p=60, m=True, lin=True, **P_); vol(S, t + 5770, t + 6080, 226, xs[0], 16, [(t + 5770, 'bondit')], z1=38, m=True, **P_); S(t + 6080, 'enlair', xs[0], z=38, m=True, **P_)(t + 6170, 'bondit', xs[0], xs[1], z=38, vz=48, d=170, m=True, **P_)(t + 6340, 'enlair', xs[1], z=48, m=True, **P_)(t + 6430, 'bondit', xs[1], xs[2], z=48, vz=42, d=170, m=True, **P_)(t + 6600, 'enlair', xs[2], z=42, m=True, **P_)
    A(t + 5660, 'rue', 398, 376, d=110, m=True, lin=True); V(t + 5770, t + 6080, 376, 340, 18, [(t + 5770, 'lvrille0'), (t + 5900, 'lhautv')], z1=48, m=True); A(t + 6080, 'lvole', 340, z=48, m=True); A(t + 6170, 'lvrille1', 340, 338, z=48, vz=54, d=170, m=True); A(t + 6340, 'lleve', 338, z=54, m=True); A(t + 6430, 'lhautv', 338, 334, z=54, vz=52, d=170, m=True); A(t + 6600, 'lvole', 334, z=52, m=True)
    vol(S, t + 6700, t + 7080, xs[2], 372, 0, [(t + 6700, 'tour0'), (t + 6900, 'bas0')], z0=42, m=True, **G_); S(t + 7080, 'plat1', 372, 382, d=260, **P_); V(t + 6700, t + 7220, 334, 214, 26, [(t + 6700, 'lsalto2'), (t + 6830, 'lsalto1'), (t + 6960, 'lsalto0'), (t + 7090, 'lvole')], z0=52); A(t + 7220, 'lpare', 214, 206, d=200)
    RALENTIS.append((t + 6700, t + 6900, .6))
    # un souffle : il salue, lame levée ; elle répond
    S(t + 7420, ['souffle0', 'souffle1'], 382, p=150)(t + 7860, 'salut0', 382)(t + 8080, 'salut1', 382, yeux='clos')(t + 8560, 'salut0', 382); A(t + 7560, ['ldroit0', 'ldroit1'], 206, p=230, expr=None); A(t + 8230, 'lsalue', 206, expr='doux'); A(t + 8800, 'lhaut', 206)
    # deux vagues de feu : elle fend la première, saute la seconde
    S(t + 8760, 'bas0', 382, 376, d=170, **P_)(t + 8960, 'leve0', 374, **P_)(t + 9130, 'leve1', 374, **P_)(t + 9330, 'hori0', 374, 368, d=170, **P_)(t + 9530, 'hori1', 366, **P_)(t + 9700, 'hori2', 366, **P_)(t + 9900, HAUTE_S, 366, p=110, **P_); trait(t + 8960, 'S', 'leve0'); trait(t + 9530, 'S', 'hori1')
    VAGUES.extend([(t + 8970, t + 9300, 330, 256, 0, 0, 'F'), (t + 9540, t + 10060, 320, 60, 0, 0, 'F')]); A(t + 9300, 'ltaille', 208); trait(t + 9300, 'L', 'ltaille'); COUPS.append((t + 9300, 254, SOL - 22, 1.5, -2.6, 'F')); ARRETS.append((t + 9300, 90)); SECOUSSES.extend([(t + 9300, .6, (1, 0)), (t + 9530, .4, (-1, 0)), (t + 8960, .4, (-1, 0))]); A(t + 9470, 'lbas', 208)
    V(t + 9690, t + 10360, 208, 244, 60, [(t + 9690, 'lvrille0'), (t + 9800, 'lvrille1'), (t + 9900, 'lsalto0'), (t + 10010, 'lsalto1'), (t + 10120, 'lsalto2'), (t + 10240, 'lhautv')]); RALENTIS.append((t + 9850, t + 10020, .6)); A(t + 10360, 'lbas', 244, 232, d=200); S(t + 10420, GARDE_S, 366, p=110, **P_)
    # tout, d'un seul élan
    t += 2300; S(t + 8480, COURSE_S, 366, 350, d=190, p=60, lin=True, **P_); A(t + 8480, 'rue', 232, 250, d=190, lin=True)
    serie([(8780, 'lhaut', 'ltaille', 22, 'haut0', 'd2', 254, 1.2), (9010, 'lbas', 'lleve', 14, 'bas0', 'hori1', 260, 1.), (9210, 'lvrille1', 'lvrille0', 20, 'haut0', 'taille0', 266, 1.), (9400, 'lhaut', 'lpare', 24, 'hori0', 'abat', 262, 1.), (9580, 'lbas', 'lleve', 22, 'bas0', 'leve0', 258, 1.1), (9900, 'lhaut', 'ltaille', 22, 'haut0', 'd2', 258, 2.)]); Q.GRAND = t + 9900; RALENTIS.append((t + 9900, t + 10080, .5))
    S(t + 10010, ['plat1', 'plat2'], None, XSF, d=640, p=70, **P_)(t + 10740, ['souffle0', 'souffle1'], XSF, p=170, **P_)(t + 11350, GARDE_S, XSF, p=150, **P_); A(t + 10010, 'lpare', 258, XLF, d=640); A(t + 10800, ['ldroit0', 'ldroit1'], XLF, p=200); A(t + 11500, LAME_L, XLF, p=130)
    POUSSIERE.extend([(t + dt + 70 * i, xx + sg * 24 * i, sg, 1.4) for dt, xx, sg in ((10020, 330, 1), (10020, 246, -1)) for i in range(3)] + [(t + 8490, 380, 1, 1.4), (t + 8490, 220, -1, 1.4)]); t -= 2300
    POUSSIERE.extend([(t + 400, XSF + 14, 1, 1.4), (t + 410, XLF - 14, -1, 1.4), (t + 4650, 398, 1, 1.7), (t + 4650, 204, -1, 1.7), (t + 5780, 220, -1, 1.4), (t + 5780, 384, 1, 1.4), (t + 7080, 386, 1, 1.6), (t + 7090, 366, -1, 1.3), (t + 7220, 208, -1, 1.4)] + [(t + dt + 70 * i, xx + sg * 24 * i, sg, 1.4) for dt, xx, sg in ((2570, 330, 1), (4790, 196, -1), (4790, 402, 1)) for i in range(3)])


def lisa_lames(): lisa_corps(Q.FILE3)


def suivi(S, L):
    """La caméra suit le milieu des deux combattants, un peu en avance sur eux."""
    l = []
    for a, b in FENETRES:
        for t in range(int(a), int(b) - 80, 80):
            m = [R.a(t + 160)[1] for R in (S, L)]; l.append((t, sum(m) / 2))
    return l
