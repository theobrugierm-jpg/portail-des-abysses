"""Introduction du jeu, 4/4 : montage. Partition des plans et des textes du conteur, fondus, rendu en 960×540 à 30 images par seconde.
Usage : python3 film.py SORTIE.mp4 POLICE.ttf [BANDE.wav]     (Crimson Pro, licence OFL, la police des textes du site ; demande ffmpeg)
        python3 film.py SORTIE.png POLICE.ttf --planche       toutes les deux secondes, une vignette"""
import os, subprocess, sys, tempfile
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageFont
import guerre as G
IPS = 30
PARTITION = [('carte', 9), ('salvene', 7), ('lumen', 7), ('erigne', 7), ('ardance', 7), ('marche', 7), ('brule', 8), ('hivers', 13), ('serment', 6), ('acte', 9), ('printemps', 7), ('morne', 7), ('combe', 16)]
TEXTES = [                                                     # début, fin (secondes dans le film), lignes
    (1.4, 4.9, ['Varennes. Un seul continent, cinq royaumes…']), (5.2, 8.7, ['… et des frontières que seules les hirondelles ignorent.']),
    (9.8, 15.4, ['À l’ouest, Salvène vit de la mer, du sel et du vent.']), (16.8, 22.4, ['À l’est, Lumen, terre de livres et de savoir.']),
    (23.8, 29.4, ['Au centre, Erigne tient debout', 'entre ses forêts et ses montagnes.']), (30.8, 36.4, ['Au sud, l’Empire d’Ardance a dompté le feu :', 'nul n’égale ses forgerons ni ses verriers.']),
    (38.2, 43.2, ['Un jour, l’Empire d’Ardance', 'franchit la frontière d’Erigne.']), (45.4, 51.0, ['Les villages de la lisière brûlèrent les premiers.']),
    (53.0, 57.6, ['Puis la guerre s’embourba dans la neige des cols.']), (59.4, 63.8, ['Elle y resta sept hivers.']), (65.8, 70.4, ['À bout de forces, l’Empire proposa un armistice.']),
    (71.6, 75.8, ['Le roi d’Erigne signa,', 'soutenu par les gens de la forêt.']), (76.3, 79.7, ['Ceux de la montagne refusèrent.']), (81.6, 86.0, ['Dix-huit ans ont passé.']), (99.6, 104.8, ['En Erigne, on appelle cela la paix.'])]
DEBUTS = np.cumsum([0] + [d for _, d in PARTITION]); FIN = int(DEBUTS[-1]); FONDU = .5
NOIR = {'morne': .9, 'combe': .7}                              # ces plans s'ouvrent depuis le noir, les autres en fondu enchaîné
prets = {}
def brut(i, t):
    n = PARTITION[i][0]
    if n not in prets: prets[n] = G.PLANS[n]()
    im = prets[n](t); return im if im.shape[0] == 540 else np.repeat(np.repeat(im, 2, 0), 2, 1)
def image(k, police):
    t = k / IPS; i = int(np.searchsorted(DEBUTS, t, 'right') - 1); u = t - DEBUTS[i]; im = brut(i, u); n = PARTITION[i][0]
    if i and n in NOIR: im = np.uint8(im * G.doux(u / NOIR[n]))
    elif i and u < FONDU: a = float(G.doux(u / FONDU)); im = np.uint8(im * a + brut(i - 1, u + PARTITION[i - 1][1]) * (1 - a))
    if i + 1 < len(PARTITION) and PARTITION[i + 1][0] in NOIR: im = np.uint8(im * G.doux((PARTITION[i][1] - u) / .6))
    im = np.uint8(im * G.doux(t / 1.) * G.doux((FIN - t) / 1.2))
    for a, b, l in TEXTES:
        if a <= t <= b: im = G.texte(im, l, police, float(G.doux((t - a) / .5) * G.doux((b - t) / .5)))
    return im
def police(f):
    p = ImageFont.truetype(f, 34)
    try: p.set_variation_by_axes([500])
    except OSError: pass
    return p
def morceau(a):
    k0, k1, sortie, f = a; p = police(f); z = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '960x540', '-r', str(IPS), '-i', '-', '-c:v', 'libx264rgb', '-crf', '0', '-preset', 'ultrafast', sortie], stdin=subprocess.PIPE)
    for k in range(k0, k1): z.stdin.write(np.ascontiguousarray(image(k, p)).tobytes())
    z.stdin.close(); assert z.wait() == 0; return sortie
if __name__ == '__main__':
    sortie, f = sys.argv[1:3]
    if '--planche' in sys.argv:
        I = [Image.fromarray(image(k, police(f))).resize((480, 270), Image.BOX) for k in range(IPS, FIN * IPS, 2 * IPS)]; z = Image.new('RGB', (480 * 5, 270 * -(-len(I) // 5))); [z.paste(x, (i % 5 * 480, i // 5 * 270)) for i, x in enumerate(I)]; z.save(sortie); sys.exit()
    with tempfile.TemporaryDirectory() as d:
        N_ = FIN * IPS; B = sorted({0, N_, *[int(x * IPS) for x in DEBUTS]}); B = sorted({*B, *[(a + b) // 2 for a, b in zip(B, B[1:])]})
        with Pool(4) as p: L = p.map(morceau, [(a, b, f'{d}/{i:03}.mkv', f) for i, (a, b) in enumerate(zip(B, B[1:]))], 1)
        open(f'{d}/l.txt', 'w').write(''.join(f"file '{x}'\n" for x in L)); son = [a for a in sys.argv[3:] if a.endswith('.wav')]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{d}/l.txt', *(['-i', son[0], '-c:a', 'aac', '-b:a', '160k', '-shortest'] if son else []), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '25', '-preset', 'medium', '-tune', 'animation', '-g', '60', '-movflags', '+faststart', sortie], check=True)
