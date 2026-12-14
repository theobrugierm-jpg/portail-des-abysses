from eng import C,ell
from grids import P
# palette propre à Lisa : brun châtain foncé, vert forêt profond, cuir
P.update({'P':'#5a3420','U':'#8a5634','X':'#2a170d','z':'#2f6a3a','I':'#1b4226','$':'#4f9a52',';':'#a8743e','-':'#6e4a26'})
def face(c):
    ell(c,12,8.8,6.2,5.6,'s');c.r(15,7,18,13,'S');ell(c,12,8.8,5.4,4.8,'s')
    c.row(14,11,13,'s');c.p(13,14,'S')
def eyes(c):
    for x0 in (8,14):
        c.r(x0,10,x0+1,11,'e');c.p(x0,10,'w');c.p(x0+1,11,'z')
    c.row(9,8,9,'X');c.row(9,14,15,'X');c.p(7,9,'X');c.p(16,9,'X')   # sourcils fins, regard vif
    c.p(7,12,'m');c.p(16,12,'m');c.p(12,13,'S');c.p(11,13,'S')
def body(c,v):
    # silhouette élancée : torse étroit, jambes longues
    c.r(9,15,15,22,';');c.r(14,15,15,22,'-')
    c.row(19,9,15,'L');c.p(12,19,'M')          # ceinture
    c.r(8,20,16,23,'z');c.r(14,20,16,23,'I');c.p(12,21,'I');c.p(12,22,'I');c.p(12,23,'I')  # jupe-tunique fendue
    c.r(9,24,10,26,'s');c.r(14,24,15,26,'S')
    c.r(9,27,10,30,'-');c.r(14,27,15,30,'-');c.row(27,9,10,';');c.row(27,14,15,';')  # bottes hautes
    c.p(8,30,'-');c.p(16,30,'-')
    if v==3:
        c.r(7,15,17,16,'n');c.row(16,7,17,'N');c.p(8,15,'N');c.p(16,15,'N');c.p(12,16,'N')   # col de fourrure
    else:
        c.r(8,15,16,16,'z');c.row(16,8,16,'I');c.p(12,16,'M')               # petite cape / mantelet
def quiver(c):
    c.r(16,9,18,17,'l');c.r(18,9,18,17,'L');c.row(9,16,18,'L')
    for (x,y) in [(16,6),(17,7),(18,5),(16,7),(18,6)]: c.p(x,y,'n')
    c.p(16,5,'D');c.p(18,4,'D');c.p(17,6,'D')
    for y in range(7,9): c.p(17,y,'T')
def bow(c,long=False):
    top,bot=(3,30) if long else (6,28);mid=(top+bot)/2;half=(bot-top)/2
    for y in range(top,bot+1):
        x=5-round(3*(1-((y-mid)/half)**2));c.p(x,y,'t');c.p(x-1,y,'T') if 9<y<bot-3 else None
    for y in range(top+1,bot): c.p(5,y,'n') if c.g[y][5]=='.' else None
    c.p(5,top,'u');c.p(5,bot,'u')
    return int(mid)
def arms(c,mid):
    c.r(6,16,8,18,'-');c.p(6,18,'L')
    c.r(1,mid-1,3,mid+1,'s');c.row(mid+1,1,3,'S');c.r(4,mid-1,6,mid,'-')
    c.r(16,16,17,20,'-');c.r(16,21,17,22,'s');c.row(22,16,17,'S')
def hair(c,v):
    if v in (4,5,6,7): return hair_free(c,v)
    ell(c,12,5.6,7,4,'P')
    c.r(5,5,6,12,'P');c.r(18,5,19,10,'P');c.r(6,5,18,6,'P')
    for x in (6,8,9,11,14,15,17): c.p(x,7,'P')
    c.p(7,8,'P');c.p(16,8,'P');c.p(11,8,'P')
    for (x,y) in [(9,2),(10,2),(11,2),(8,3),(7,4),(13,3)]: c.p(x,y,'U')
    for (x,y) in [(17,4),(18,6),(5,11),(19,9),(12,7)]: c.p(x,y,'X')
    if v==1:   # queue de cheval haute qui balance
        c.r(17,1,19,3,'P');c.p(18,1,'U')
        for y in range(3,18):
            x=20+(1 if 6<y<13 else 0);c.p(x,y,'P');c.p(x+1,y,'X' if y%3 else 'P');c.p(x-1,y,'P') if y<8 else None
        c.p(20,18,'P');c.p(21,18,'X');c.r(17,2,18,2,'z')
    if v==4:   # cheveux longs lâchés, qui tombent dans le dos
        c.r(4,6,6,21,'P');c.r(18,6,20,20,'P');c.r(17,5,19,7,'P')
        for y in range(8,22,3): c.p(4,y,'U')
        for y in range(9,21,4): c.p(20,y,'X')
        c.p(6,21,'X');c.p(5,22,'P');c.p(4,22,'X');c.p(19,21,'P');c.p(20,21,'X');c.p(18,21,'X')
        c.p(5,12,'X');c.p(19,14,'U')
    if v==3:   # longue tresse sur l'épaule + bandeau
        for y in range(11,23):
            c.p(5,y,'P' if y%2 else 'U');c.p(6,y,'X' if y%2 else 'P')
        c.row(23,5,6,'z');c.p(5,24,'P');c.p(6,24,'X')
        c.row(5,6,18,'z');c.row(6,5,6,'z');c.p(19,5,'z');c.p(20,4,'z');c.p(21,3,'D');c.p(21,4,'n');c.p(22,2,'D')  # bandeau + plume
def hair_free(c,v=4):
    # cheveux longs lâchés ; v4 raie au milieu, v5 raie sur le côté, v6 mèches rideau, v7 demi-queue
    ell(c,12,4.2,7.2,2.8,'P');c.r(4,6,6,21,'P');c.r(18,6,20,20,'P')
    for x in range(5,20):
        for y in range(4,9):
            d=abs(x-12)
            if v==4:
                if (y==4 and d>=1) or (y==5 and d>=3) or (y==6 and d>=5) or (y>=7 and d>=6): c.p(x,y,'P')
            elif v==7:
                if (y==4 and d>=3) or (y==5 and d>=5) or y>=6 and d>=6: c.p(x,y,'P')
            elif v==5:   # raie côté gauche, grande mèche balayée vers la droite
                if y==4 or (y==5 and x>=8) or (y==6 and (x<=6 or x>=10)) or (y==7 and (x<=6 or x>=12)) or (y==8 and (x<=6 or x>=15)): c.p(x,y,'P')
            elif v==6:   # mèches rideau : courtes au centre, plus longues sur les tempes
                if (y==4 and x!=10) or (y==5 and (x<=8 or x>=13)) or (y==6 and (x<=7 or x>=15)) or (y>=7 and (x<=6 or x>=17)): c.p(x,y,'P')
    if v==4: c.p(12,2,'X');c.p(12,3,'X');c.p(11,4,'X');c.p(13,4,'X')
    if v==5:
        c.p(8,2,'X');c.p(8,3,'X');c.p(7,4,'X');c.p(9,4,'X')
        for (x,y) in [(10,5),(12,5),(13,6),(15,7),(17,8)]: c.p(x,y,'U')
        c.p(16,7,'X');c.p(14,6,'X')
    if v==6:   # raie légèrement décalée, côté droit glissé derrière l'oreille
        c.p(10,2,'X');c.p(10,3,'X');c.p(9,4,'X');c.p(11,4,'X')
        c.r(18,8,18,12,'.');c.r(17,9,18,11,'S');c.p(18,10,'s');c.p(17,8,'P')
        c.r(19,6,20,20,'P');c.p(19,8,'X');c.p(19,13,'U');c.p(18,6,'P');c.p(18,7,'P')
        c.p(20,7,'D');c.p(21,8,'D');c.p(20,8,'M')   # petite fleur des montagnes
    if v==7:   # demi-queue : dessus ramené en petit chignon noué de vert, front dégagé
        ell(c,12,1.2,2.6,1.6,'P');c.p(11,0,'U');c.p(13,1,'X');c.row(3,10,14,'z');c.p(12,3,'$')
        for (x,y) in [(9,4),(15,4),(8,5),(16,5)]: c.p(x,y,'X')
        c.p(7,9,'P');c.p(17,9,'P')
    for (x,y) in [(9,2),(10,2),(14,2),(15,2),(16,3)]: c.p(x,y,'U')
    for y in range(8,22,3): c.p(4,y,'U')
    for y in range(9,21,4): c.p(20,y,'X')
    c.p(6,21,'X');c.p(5,22,'P');c.p(4,22,'X');c.p(19,21,'P');c.p(20,21,'X');c.p(18,21,'X');c.p(5,12,'X');c.p(19,14,'U')
def hood(c):
    for y in range(0,17):
        for x in range(2,23):
            if ((x-12)/8.4)**2+((y-8)/7.6)**2<=1 and c.g[y][x] in '.':c.p(x,y,'z')
    for y in range(0,17):
        for x in range(2,23):
            if c.g[y][x]=='z' and any((c.g[y+dy][x+dx] if 0<=y+dy<32 and 0<=x+dx<32 else '.') in 'sSPUX' for dx,dy in((1,0),(-1,0),(0,1),(0,-1))): c.p(x,y,'$')
    c.r(19,7,20,13,'I')
def build(v):
    c=C(32,32)
    quiver(c)
    mid=bow(c,long=(v==2))
    body(c,v)
    if v>=4: hair(c,v)
    if v==2:
        ell(c,12,7,9,7.2,'z');c.r(4,7,20,15,'z');c.r(17,3,21,15,'I');c.r(3,10,4,15,'I')
    face(c)
    if v!=2: hair(c,v)
    else:
        # capuche relevée : seule la frange et deux longues mèches dépassent
        c.r(6,4,18,5,'P');ell(c,12,4.6,6.4,2.2,'P')
        for x in (6,8,9,11,14,15,17): c.p(x,6,'P')
        c.p(7,7,'P');c.p(16,7,'P');c.p(10,4,'U');c.p(13,4,'U');c.p(12,6,'X')
        c.r(5,6,6,19,'P');c.r(18,6,19,17,'P');c.p(5,10,'U');c.p(5,14,'U');c.p(19,12,'X');c.p(6,20,'P')
        for y in range(0,17):
            for x in range(1,24):
                if c.g[y][x] in 'zI' and any(c.g[y+dy][x+dx] in 'PUX' for dx,dy in((1,0),(-1,0),(0,1),(0,-1)) if 0<=y+dy<32): c.p(x,y,'$')
    eyes(c)
    arms(c,mid)
    # feuilles animées
    for (x,y,col) in [(27,10,'F'),(25,22,'E'),(29,17,'F')]: c.p(x,y,col)
    for x in range(10,15):
        if c.g[15][x] not in '.o' and c.g[14][x] in 'sS': c.p(x,15,'o')
    c.outline()
    return c.rows()
