# Convertit un sprite PNG (par ex. généré sur sprite-ai.art puis retouché) en grille + palette
# au format du jeu, et l'écrit dans jeu/js/sprites-betes.js sous la clé donnée.
# Usage : python3 outils/sprites/png_vers_grille.py outils/sprites-ia/lisa-f1.png lisa
import sys,json
from PIL import Image
CHARS='abcdefghijklmnpqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!?#$%&*+-=:;<>@^_~'+''.join(chr(c) for c in range(0xC0,0x250))  # ni '.' (vide) ni 'o' (contour teinté)
def convert(path):
    im=Image.open(path).convert('RGBA');w,h=im.size;px=im.load();pal={};rows=[]
    for y in range(h):
        r=''
        for x in range(w):
            c=px[x,y]
            if c[3]<128: r+='.';continue
            hx='#%02x%02x%02x'%c[:3]
            if hx not in pal: pal[hx]=CHARS[len(pal)]
            r+=pal[hx]
        rows.append(r)
    return {'g':rows,'p':{v:k for k,v in pal.items()}}
if __name__=='__main__':
    src,key=sys.argv[1],sys.argv[2];f='jeu/js/sprites-betes.js'
    s=open(f,encoding='utf-8').read();head,body=s.split('const MON=',1)
    M=json.loads(body.rstrip().rstrip(';'));M[key]=convert(src)
    open(f,'w',encoding='utf-8').write(head+'const MON='+json.dumps(M,separators=(',',':'),ensure_ascii=False)+';\n')
    print(key,len(M[key]['p']),'couleurs')
