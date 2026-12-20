# Convertit les sprites validés de la nouvelle DA (outils/sprites-ia/*.png) en données de jeu
# et les écrit dans jeu/js/sprites-da.js (ajoutés à MON). À relancer après chaque nouveau sprite validé.
# Usage : python3 outils/sprites/integrer_da.py
import sys,os,json
sys.path.insert(0,os.path.dirname(__file__))
from PIL import Image
from png_vers_grille import convert
from anim_attente import pose as respire
D='outils/sprites-ia/'
M={}
def ajoute(key,im):
    im.save('/tmp/_da.png');M[key]=convert('/tmp/_da.png')

# Formes d'évolution (images fixes 64x64)
for nom in ('lisa','elodie','tobie'):
    for f in (1,2,3,4): ajoute(f'{nom}_f{f}',Image.open(f'{D}{nom}-f{f}.png').convert('RGBA'))
for f in (1,2): ajoute(f'ormond_f{f}',Image.open(f'{D}ormond-f{f}.png').convert('RGBA'))

# Lisa : attente en 4 images (respiration)
lisa=Image.open(D+'lisa-f1.png').convert('RGBA')
for i,(dy,sw) in enumerate([(0,0),(1,0),(1,1),(0,1)]): ajoute('lisa' if i==0 else f'lisa_a{i}',respire(lisa,dy,sw))

# Tobie : attente en 4 images (respiration), même principe que Lisa
tob=Image.open(D+'tobie-f1.png').convert('RGBA')
for i,(dy,sw) in enumerate([(0,0),(1,0),(1,1),(0,1)]): ajoute('tobie' if i==0 else f'tobie_a{i}',respire(tob,dy,sw))

# Elodie : planche d'animation (cases de 80x64) : rangée 0 attente x4, rangées 1-2 attaque x12, rangée 3 effets x3
P=Image.open(D+'elodie-anim.png').convert('RGBA')
case=lambda r,c:P.crop((c*80,r*64,c*80+80,r*64+64))
def additif(base,fx):   # effet lumineux ajouté par-dessus (mélange additif)
    out=base.copy();o=out.load();f=fx.load()
    for y in range(64):
        for x in range(80):
            a=f[x,y]
            if not a[3]:continue
            b=o[x,y];k=a[3]/255
            o[x,y]=tuple(min(255,int(b[i]*(b[3]/255)+a[i]*k)) for i in range(3))+(max(b[3],a[3]),)
    return out
for i in range(4): ajoute(f'elo_a{i}',case(0,i))
FX={5:case(3,0),6:case(3,1),7:case(3,2)}
for i in range(12):
    im=case(1+i//6,i%6)
    ajoute(f'elo_k{i}',additif(im,FX[i]) if i in FX else im)

open('jeu/js/sprites-da.js','w',encoding='utf-8').write(
 '/* Sprites de la nouvelle DA (64x64, attente et attaque). Généré par outils/sprites/integrer_da.py : ne pas modifier à la main. */\n'
 'Object.assign(MON,'+json.dumps(M,separators=(',',':'),ensure_ascii=False)+');\n')
print(len(M),'sprites ->',os.path.getsize('jeu/js/sprites-da.js')//1024,'Ko')
