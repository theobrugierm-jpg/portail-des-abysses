import sys,importlib;sys.path.insert(0,'.')
from PIL import Image
from grids import P
def img(g,sc):
    w=len(g[0]);h=len(g);im=Image.new('RGB',(w*sc,h*sc),(58,32,27))
    px=im.load()
    for y,r in enumerate(g):
        for x,ch in enumerate(r):
            if ch in P:
                col=tuple(int(P[ch][k:k+2],16) for k in (1,3,5))
                for i in range(sc):
                    for j in range(sc): px[x*sc+i,y*sc+j]=col
    return im
import tobie,lancer,fermiere,sorcier,bandit,biblio,tobie_evo
gs=[]
for n in sys.argv[1:]:
    if n.startswith("t"): gs.append(tobie.build(int(n[1])))
    elif n.startswith("L"): gs.append(lancer.build(int(n[1])))
    elif n.startswith("F"): gs.append(fermiere.build(int(n[1])))
    elif n.startswith("W"): gs.append(sorcier.build(int(n[1])))
    elif n.startswith("X"): gs.append(bandit.build(int(n[1])))
    elif n.startswith("B"): gs.append(biblio.build(int(n[1])))
    elif n.startswith("E"): gs.append(tobie_evo.build(int(n[1])))
    elif n.startswith("knight"): gs.append(importlib.import_module(n).build())
    else: import grids; gs.append(getattr(grids,n))
ims=[img(g,384//len(g)) for g in gs]
W=Image.new('RGB',(sum(i.width+20 for i in ims),400),(30,15,12));x=0
for i in ims: W.paste(i,(x,0));x+=i.width+20
W.save('/tmp/k.png')
