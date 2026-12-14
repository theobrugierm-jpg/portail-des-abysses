import sys;sys.path.insert(0,'.')
from grids import *
from PIL import Image
def img(g,sc):
    w=max(len(r) for r in g);h=len(g)
    im=Image.new('RGBA',(w*sc,h*sc),(58,32,27,255))
    for y,r in enumerate(g):
        for x,c in enumerate(r):
            if c in P:
                for i in range(sc):
                    for j in range(sc): im.putpixel((x*sc+i,y*sc+j),tuple(int(P[c][k:k+2],16) for k in (1,3,5))+(255,))
    return im
import grids
gs=[getattr(grids,n) for n in sys.argv[1:]]
for n,g in zip(sys.argv[1:],gs): print(n,len(g),sorted(set(len(r) for r in g)))
ims=[img(g,384//len(g)) for g in gs]
W=Image.new('RGBA',(sum(i.width for i in ims)+20*len(ims),400),(30,15,12,255));x=0
for i in ims: W.paste(i,(x,0));x+=i.width+20
W.save('/tmp/k.png')
