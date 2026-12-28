"""Musique de l'aventure d'Elodie (demande de Théo, 28/12/2026) : morceaux choisis, mis à la même force et écrits dans plateforme/sons/musique/ (MP3 rangé dans un .js, comme les sons).
Pack « Emotional and Cinematic Music Pack for RPGs » de Lulle Music, licence CC BY 4.0 : l'auteur est cité dans l'écran Crédits du menu, à garder.
Usage : python3 outils/sons/musique.py DOSSIER_DU_PACK [nom=fichier.wav …]     (demande numpy, scipy et ffmpeg)"""
import json, os, re, subprocess, sys
import numpy as np
from sons import F, SORTIE, mp3

# nom chez nous : morceau du pack
MORCEAUX = {'village': 'ATownInTheHills.wav', 'combat': 'Battle.wav', 'feu-de-camp': 'CampfireStories.wav', 'adieu': 'FarewellWaltz.wav', 'seule': 'LeavingShore.wav', 'ensemble': 'SunriseOverTheRuins.wav'}
FORCE = -18.                                                  # force moyenne visée (LUFS), avant le réglage de chaque morceau dans aventures/sons.js

def preparer(nom, fichier):
    mesure = subprocess.run(['ffmpeg', '-i', fichier, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    gain = 10 ** ((FORCE - float(re.findall(r'I:\s+(-?[\d.]+) LUFS', mesure)[-1])) / 20)
    brut = subprocess.run(['ffmpeg', '-v', 'error', '-i', fichier, '-ac', '2', '-ar', str(F), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(brut, np.float32).reshape(-1, 2).astype(float) * gain; a *= min(1, .97 / np.abs(a).max())
    with open(os.path.join(SORTIE, 'musique', nom + '.js'), 'w') as f: f.write(f"SONS.recu({json.dumps({nom: mp3(a, '96k')})}, {len(a) / F:g});\n")

if __name__ == '__main__':
    os.makedirs(os.path.join(SORTIE, 'musique'), exist_ok=True)
    for nom, fichier in {**MORCEAUX, **dict(x.split('=', 1) for x in sys.argv[2:])}.items(): preparer(nom, os.path.join(sys.argv[1], fichier))
