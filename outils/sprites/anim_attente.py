# Fabrique 4 images d'attente (respiration) à partir d'un sprite PNG 64x64,
# les ajoute dans jeu/js/sprites-betes.js (clés <nom>, <nom>_a1, <nom>_a2, <nom>_a3)
# et enregistre une bande de contrôle <png>_attente.png.
# Usage : python3 outils/sprites/anim_attente.py outils/sprites-ia/lisa-f1.png lisa
#
# Principe : les jambes ne bougent pas. Au-dessus de la couture (milieu de la jupe),
# le buste et la tête descendent d'1 px (expiration). Les cheveux et la cape, à l'arrière
# du personnage, se décalent d'1 px avec un temps de retard pour donner du mouvement.
import sys,json
from PIL import Image
from png_vers_grille import convert

COUTURE=44      # lignes au-dessus : buste + tête ; en dessous : jambes fixes
ARRIERE=23      # colonnes à gauche de cette limite : cheveux et cape (personnage tourné vers la droite)
# (descente du buste, recul des cheveux/cape) pour chaque image
POSES=[(0,0),(1,0),(1,1),(0,1)]

def pose(src,dy,sway):
    w,h=src.size;s=src.load();out=src.copy();o=out.load()
    for y in range(h):
        for x in range(w):
            sy=y-dy if y<=COUTURE else y          # buste et tête descendent
            sx=x+sway if x<ARRIERE and 6<=y<=COUTURE+6 else x   # cheveux/cape reculent d'1 px
            o[x,y]=s[min(w-1,sx),sy] if sy>=0 else (0,0,0,0)
    return out

if __name__=='__main__':
    png,key=sys.argv[1],sys.argv[2]
    src=Image.open(png).convert('RGBA');frames=[pose(src,dy,sw) for dy,sw in POSES]
    f='jeu/js/sprites-betes.js';s=open(f,encoding='utf-8').read();head,body=s.split('const MON=',1)
    M=json.loads(body.rstrip().rstrip(';'))
    for i,im in enumerate(frames):
        tmp='/tmp/_pose.png';im.save(tmp);M[key if i==0 else f'{key}_a{i}']=convert(tmp)
    open(f,'w',encoding='utf-8').write(head+'const MON='+json.dumps(M,separators=(',',':'),ensure_ascii=False)+';\n')
    strip=Image.new('RGBA',(64*len(frames),64))
    for i,im in enumerate(frames):strip.paste(im,(64*i,0))
    strip.save(png.replace('.png','_attente.png'))
    print(key,len(frames),'images')
