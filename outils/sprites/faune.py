# Faune d'Erigne, lot 1 (32x32, tournés vers la gauche). Chaque animal : sauvage + corrompu (sous emprise).
from eng import C,ell
import random
P={'o':'#1a1012','e':'#1a1012','w':'#ffffff','n':'#2a1a14','h':'#3a2a20',
'c':'#9a6a3e','C':'#6e4a2a','k':'#c49a6a','K':'#ecdcbc','a':'#dccca4','A':'#a08a60',
'g':'#8a8a90','G':'#5a5a64','j':'#cfcfd4','J':'#3a3a44',
'b':'#a08460','B':'#74583c','i':'#d8c8a8','r':'#6e5e4a','R':'#4a3e30','p':'#8c8c92','q':'#b8b8be',
'f':'#5e3c22','F':'#3a2414','l':'#e0c890','y':'#e8b840','Y':'#fff0a0','u':'#7ab0ff','U':'#d8ecff',
'm':'#9a7450','M':'#6a4e34','Q':'#ccae86',
'v':'#262634','V':'#3e3e56','s':'#5a4a86','x':'#707088','T':'#5a3c22','t':'#6e4628','N':'#4a2e1a','z':'#c09878',
'd':'#3e86c4','D':'#9ccaee','W':'#f2f2f6','H':'#c4c8d8','Z':'#e8c860','L':'#fff8d0','E':'#7fc06a'}
def deer(c,body,shade,light,cream,ant,antS):
    ell(c,18,19,8.5,5,body);c.row(14,13,23,shade);ell(c,18,22.5,6,1.8,light);ell(c,25.5,18,2,2.4,cream);c.p(27,16,cream)
    ell(c,11,15,2.8,4.5,body);c.r(12,12,13,17,shade);ell(c,10.5,17.5,2,2,cream)
    ell(c,7,10,3.6,2.6,body);c.r(2,10,5,12,body);c.r(2,12,5,12,light);c.p(2,10,'n');c.p(2,11,'n')
    c.p(7,9,'e');c.p(8,9,'e');c.p(7,9,'w')
    c.r(10,6,11,8,body);c.p(11,7,light)
    for (x,y) in [(8,7),(8,6),(8,5),(8,4),(8,3),(8,2),(7,4),(6,3),(6,2),(9,3),(10,2),(10,1),(7,1)]: c.p(x,y,ant)
    for (x,y) in [(10,6),(10,5),(11,4),(11,3),(12,2),(12,1),(12,4),(13,3)]: c.p(x,y,antS)
    for x0 in (12,15,21,24):
        c.r(x0,23,x0+1,28,body if x0 in (12,21) else shade);c.r(x0,29,x0+1,29,'h')
    ell(c,22.5,21,2.6,3,body)
def cerf():
    c=C(32,32);deer(c,'c','C','k','K','a','A')
    for (x,y) in [(16,17),(19,16),(22,17)]: c.p(x,y,'k')          # taches de faon estompées
    c.p(28,26,'E');c.p(3,26,'E');c.p(29,22,'E')
    return c
def cerf_blanc():
    c=C(32,32);deer(c,'W','H','W','L','Z','y')
    c.p(7,9,'Z');c.p(8,9,'y')
    for (x,y) in [(4,4),(14,1),(28,10),(29,24),(2,20),(16,8)]: c.p(x,y,'L')
    for (x,y) in [(5,5),(15,2),(28,11)]: c.p(x,y,'Y')
    return c
def loup():
    c=C(32,32)
    r=[(26,16),(27,17),(28,18),(29,19),(29,20),(28,21)]
    ell(c,27.5,18.5,2.6,3,'g');c.p(29,21,'j');c.p(28,22,'j')
    ell(c,18,19,8.5,4.8,'g');c.row(14,12,24,'G');c.row(15,14,22,'G');ell(c,17,22.5,6,1.6,'j')
    ell(c,12,16,3.4,4.4,'g');c.r(11,18,13,20,'j');c.p(10,19,'j')
    ell(c,8,13,4.4,3.6,'g');c.r(2,14,6,16,'g');c.r(2,16,6,17,'j');c.p(2,14,'e');c.p(1,15,'e')
    c.r(3,17,5,17,'J')
    for (x,y) in [(8,8),(8,9),(9,9),(9,10),(7,10)]: c.p(x,y,'G')
    for (x,y) in [(11,9),(11,10),(12,10),(10,10)]: c.p(x,y,'G')
    c.p(6,12,'J');c.p(7,12,'J');c.p(6,13,'e');c.p(7,13,'y')            # œil jaune, sourcil sombre
    for x0 in (11,14,21,24):
        c.r(x0,23,x0+1,28,'g' if x0 in (11,21) else 'G');c.r(x0-1,29,x0+1,29,'J')
    ell(c,22,21,2.6,3,'g')
    return c
def bouquetin():
    c=C(32,32)
    ell(c,18,19,8,5.4,'b');c.row(14,13,23,'B');ell(c,18,22.5,6,1.8,'i');c.p(26,17,'B');c.p(27,16,'B')
    ell(c,11,15,3,4,'b');c.r(12,12,13,18,'B')
    ell(c,8,12,3.6,3,'b');c.r(4,13,6,15,'b');c.r(4,15,6,15,'i');c.p(3,14,'n')
    c.p(6,16,'B');c.p(6,17,'B');c.p(7,17,'B');c.p(6,18,'B')              # barbiche
    c.p(7,11,'e');c.p(8,11,'e');c.p(7,11,'w')
    arc=[(9,8),(9,7),(10,6),(10,5),(11,4),(12,3),(13,2),(14,2),(15,2),(16,3),(17,4),(17,5),(18,6),(18,7)]
    for k,(x,y) in enumerate(arc):
        c.p(x,y,'R' if k%2 else 'r')
        if k<8: c.p(x+1,y,'r' if k%2 else 'R')
    for x0 in (12,15,21,24):
        c.r(x0,24,x0+1,28,'b' if x0 in (12,21) else 'B');c.r(x0,29,x0+1,29,'h')
    c.r(8,30,28,31,'p');c.row(30,10,26,'q')                              # rocher
    return c
def aigle():
    # perché sur un rocher, ailes à demi levées, crépitant d'éclairs
    c=C(32,32)
    c.r(9,28,26,31,'p');c.row(28,11,24,'q');c.p(8,30,'p');c.p(27,30,'p')        # rocher
    # aile arrière levée
    for k in range(9):
        c.r(18+k,4+k//2,20+k,14,'F')
    for (x,y) in [(27,5),(28,7),(29,9),(26,3)]: c.p(x,y,'F')
    # queue
    c.r(20,23,25,26,'f');c.p(26,25,'f');c.r(21,26,25,26,'F')
    # corps
    ell(c,17,19,5.4,6.4,'f');ell(c,15,20,3,4.6,'F')
    for (x,y) in [(14,18),(16,21),(14,23),(17,24)]: c.p(x,y,'l')            # poitrail moucheté
    # aile avant levée, plumes étagées
    for k in range(8):
        c.r(16+k,6+k//2,18+k,17,'f')
    for (x,y) in [(24,8),(25,10),(23,6),(21,5)]: c.p(x,y,'f')
    for (x,y) in [(18,9),(19,12),(20,15),(21,11),(22,14),(23,12)]: c.p(x,y,'F')
    for (x,y) in [(17,8),(20,8),(22,9)]: c.p(x,y,'l')
    # tête dorée, bec crochu, regard perçant
    ell(c,12,11,3.6,3.2,'l');ell(c,13.5,13.6,2.6,1.6,'l');c.p(14,9,'l')
    c.p(11,10,'e');c.p(10,9,'F');c.p(11,9,'F');c.p(12,9,'F')
    c.r(7,11,9,12,'y');c.p(6,12,'y');c.p(6,13,'F');c.p(7,13,'F')
    # serres sur le rocher
    c.r(14,25,14,27,'y');c.r(18,25,18,27,'y');c.p(13,27,'y');c.p(17,27,'y')
    # éclairs
    for (x,y) in [(27,2),(28,3),(27,4),(28,5),(4,6),(5,7),(4,8),(5,9),(29,14),(30,15),(29,16),(22,3),(23,4)]: c.p(x,y,'u')
    for (x,y) in [(28,4),(5,8),(30,14),(23,3)]: c.p(x,y,'U')
    return c
def marmotte():
    c=C(32,32)
    ell(c,22,26,3,1.6,'M')                                                # queue
    ell(c,16,20,6,8,'m');ell(c,15,21,3.6,6,'Q');c.r(20,14,22,26,'M')
    ell(c,15,9,5,4.6,'m');ell(c,13,11,2.8,2,'Q');c.p(10,10,'n');c.p(11,10,'n')
    c.p(12,13,'w');c.p(13,13,'w')                                         # incisives
    c.p(13,8,'e');c.p(17,8,'e');c.p(13,7,'w');c.p(17,7,'w')
    ell(c,12,5,1.4,1.2,'M');ell(c,18,5,1.4,1.2,'M')
    c.r(11,15,13,16,'M');c.r(16,15,18,16,'M');c.p(11,17,'h');c.p(16,17,'h')   # pattes jointes
    c.r(11,27,14,28,'M');c.r(17,27,20,28,'M');c.row(29,10,21,'E')
    for (x,y) in [(8,28),(23,29),(6,29)]: c.p(x,y,'E')
    return c
def corbeau():
    c=C(32,32)
    c.r(6,26,27,27,'T');c.p(28,26,'T');c.p(5,27,'N')                     # branche
    c.r(22,19,28,21,'v');c.p(29,20,'v');c.p(28,22,'V')                   # queue
    ell(c,17,17,6,5,'v');ell(c,19,16.5,5,3.6,'V')
    for x in range(16,24,2): c.p(x,18,'s');c.p(x+1,15,'s')
    ell(c,11,11,4,3.6,'v');c.p(13,8,'v');c.p(14,9,'v')
    for (x,y) in [(9,14),(10,15),(12,15),(11,16)]: c.p(x,y,'V')         # plumes du cou hérissées
    c.r(4,11,7,12,'x');c.p(3,12,'x');c.p(4,13,'V');c.row(12,4,6,'V')
    c.p(10,10,'e');c.p(9,10,'w');c.p(11,9,'s');c.p(13,10,'s')
    c.r(15,22,15,25,'x');c.r(18,22,18,25,'x');c.p(14,25,'x');c.p(17,25,'x')
    return c
def loutre():
    c=C(32,32)
    ell(c,17,18,10,3.6,'t');ell(c,17,20,8,1.6,'z');c.row(15,12,24,'N')
    c.r(26,18,29,19,'t');c.p(30,19,'N');c.p(31,20,'N')
    ell(c,6,16,3.8,3.2,'t');c.r(2,17,5,19,'z');c.p(1,17,'e');c.p(2,17,'e')
    c.p(6,15,'e');c.p(6,14,'w');c.r(8,13,9,13,'t');c.p(9,12,'t')
    for (x,y) in [(0,19),(1,20),(3,20)]: c.p(x,y,'D')
    c.r(2,20,4,21,'w');c.p(3,21,'y')                                     # petit poisson tenu en gueule
    for x in range(0,32):
        for y in range(21,26):
            if y>=21+((x//3)%2) : c.p(x,y,'d')
    for (x,y) in [(3,22),(8,23),(14,22),(19,23),(25,22),(29,23),(11,24),(22,24)]: c.p(x,y,'D')
    for (x,y) in [(20,10),(23,12),(9,8)]: c.p(x,y,'D')
    return c

def line(c,x0,y0,x1,y1,col,w=1):
    n=max(abs(x1-x0),abs(y1-y0)) or 1
    for i in range(n+1):
        x=round(x0+(x1-x0)*i/n);y=round(y0+(y1-y0)*i/n)
        for dx in range(w):
            for dy in range(w): c.p(x+dx-w//2,y+dy-w//2,col)
def cerf_blanc48():
    # Blanche-Ramure, cerf blanc légendaire (Lumière) : grand, tête haute, ramure d'or, halo
    c=C(48,48)
    for a in range(0,360,20):                                     # halo derrière la tête
        import math
        x=round(13+11*math.cos(math.radians(a)));y=round(9+8*math.sin(math.radians(a)))
        c.p(x,y,'Y' if a%40 else 'L')
    # queue en volutes de lumière
    for (x,y) in [(39,25),(40,24),(41,24),(42,25),(42,26),(41,27),(43,23),(44,22)]: c.p(x,y,'L')
    ell(c,28,28,12,6.5,'W');ell(c,29,31.5,10,2.2,'H');c.row(22,22,36,'H');c.row(21,26,33,'H')
    ell(c,37,28,3.4,4,'L');ell(c,20,28,3,3.6,'L')
    for (x,y) in [(27,26),(28,26),(29,27),(29,28),(28,29),(27,28),(26,27)]: c.p(x,y,'Y')   # marque solaire sur le flanc
    c.p(28,27,'Z')
    # cou dressé, crinière de lumière
    for k in range(8):
        ell(c,17-k*0.5,26-k*1.25,4,3,'W')
    c.r(18,18,19,26,'H')
    for (x,y) in [(13,20),(12,23),(14,26),(13,17)]: c.p(x,y,'L');c.p(x-1,y+1,'L')
    # tête
    ell(c,11,13,5.4,3.8,'W');c.r(3,13,7,16,'W');c.r(3,16,8,17,'H');c.p(2,14,'H')
    c.r(2,13,3,14,'n');c.p(4,16,'H')
    c.r(10,11,12,12,'Z');c.p(11,11,'Y');c.p(10,12,'y');c.p(9,11,'H');c.p(13,12,'H')   # œil d'or
    c.p(8,14,'H');c.p(9,15,'H')
    c.r(15,9,17,11,'W');c.p(17,9,'H');c.p(16,10,'L')                                      # oreille
    # ramure d'or à nombreux andouillers
    for (x0,y0,x1,y1) in [(12,9,8,1),(8,1,5,0),(10,5,5,4),(9,3,11,0),(14,9,21,1),(21,1,24,0),(17,5,22,6),(19,3,19,0),(16,7,13,5)]:
        line(c,x0,y0,x1,y1,'Z')
    for (x,y) in [(12,8),(11,7),(14,8),(15,7),(18,4),(20,2)]: c.p(x,y,'y')
    for (x,y) in [(8,1),(5,0),(24,0),(19,0),(11,0),(22,6),(5,4)]: c.p(x,y,'Y')
    # pattes fines, sabots dorés
    for (x0,sh) in [(18,0),(22,1),(33,0),(37,1)]:
        c.r(x0,33,x0+1,43,'H' if sh else 'W');c.p(x0,38,'H');c.r(x0,44,x0+1,45,'Z')
    ell(c,35,31,3.6,3.6,'W')
    for (x,y) in [(5,30),(44,12),(30,18),(2,38),(45,40),(26,8)]: c.p(x,y,'L')
    for (x,y) in [(4,31),(43,13),(29,19)]: c.p(x,y,'Y')
    return c
def aigle48():
    # Serre-Orage, aigle des orages (Foudre) : ailes déployées en blason, tête tournée, éclairs
    c=C(48,48)
    c.r(12,42,36,47,'p');c.row(42,14,34,'q');c.p(11,45,'p');c.p(37,45,'p');c.p(20,44,'q');c.p(30,46,'q')
    # ailes : grandes rémiges en éventail
    for side in (-1,1):
        sx=24+side*4;sy=22
        tips=[(24+side*22,3),(24+side*23,8),(24+side*23,13),(24+side*22,18),(24+side*20,23),(24+side*17,27)]
        for k,(tx,ty) in enumerate(tips):
            line(c,sx,sy,tx,ty,'F' if k%2 else 'f',3)
            c.p(tx,ty,'l' if k%2 else 'F')
        for k,(tx,ty) in enumerate(tips[:4]):                     # couvertures claires
            mx=round(sx+(tx-sx)*0.32);my=round(sy+(ty-sy)*0.32)
            line(c,sx,sy,mx,my,'l' if k%2==0 else 'f',2)
    # queue en éventail
    for k,x in enumerate(range(19,30,2)):
        line(c,24,34,x,40,'F' if k%2 else 'f',2)
    # corps
    ell(c,24,29,6,8,'f');ell(c,24,31,3.6,5.6,'F')
    for (x,y) in [(22,27),(25,29),(23,32),(26,33),(24,25),(21,30)]: c.p(x,y,'l')
    # tête dorée tournée vers la gauche
    ell(c,23,16,4.8,4.4,'l');ell(c,25,19,3.6,2,'l');c.r(26,14,27,18,'f')
    c.r(20,14,21,14,'F');c.p(19,14,'F');c.p(21,15,'U');c.p(20,15,'e')                  # regard électrique
    c.r(16,16,18,17,'y');c.r(15,17,16,18,'y');c.p(15,19,'F');c.p(16,19,'F');c.p(18,16,'Y')   # bec crochu
    for (x,y) in [(25,11),(26,12),(27,11),(28,12)]: c.p(x,y,'l')                       # plumes de crête
    c.p(26,10,'U');c.p(28,11,'u')
    # serres
    for x in (20,27):
        c.r(x,37,x+1,41,'y');c.p(x-1,42,'F');c.p(x+2,42,'F');c.p(x,42,'F')
    # éclairs le long des ailes
    for path in [[(1,10),(3,12),(1,14),(3,16)],[(46,10),(44,12),(46,14),(44,16)],[(8,1),(10,3),(8,5)],[(40,1),(38,3),(40,5)],[(4,24),(6,26),(4,28)],[(44,24),(42,26),(44,28)]]:
        for (a,b) in zip(path,path[1:]): line(c,a[0],a[1],b[0],b[1],'u')
        c.p(path[1][0],path[1][1],'U')
    return c

ANIMAUX=[('cerf',cerf),('loup',loup),('bouquetin',bouquetin),('aigle',aigle48),('marmotte',marmotte),('corbeau',corbeau),('loutre',loutre),('cerf_blanc',cerf_blanc48)]
def sauvage(nom):
    c=dict(ANIMAUX)[nom]();c.outline();return c.rows(),P
def mix(h1,h2,t):
    a=[int(h1[i:i+2],16) for i in (1,3,5)];b=[int(h2[i:i+2],16) for i in (1,3,5)]
    return '#'+''.join('%02x'%round(a[k]*(1-t)+b[k]*t) for k in range(3))
def corrompu(nom):
    # même animal sous l'emprise de l'ombre : teintes ternies vers le violet, yeux luisants, veines et particules d'ombre
    c=dict(ANIMAUX)[nom]()
    rnd=random.Random(nom)
    N=c.w
    cells=[(x,y) for y in range(N) for x in range(N) if c.g[y][x] not in '.eowpqdD']
    for (x,y) in rnd.sample(cells,max(3,len(cells)//45)):      # veines d'ombre : courtes traînées
        for _ in range(rnd.randint(2,4)):
            if 0<=x<N and 0<=y<N and c.g[y][x] not in '.eow': c.p(x,y,'!')
            x+=rnd.choice((-1,0,1));y+=rnd.choice((0,1))
    for y in range(N):
        for x in range(N):
            if c.g[y][x]=='e': c.p(x,y,'?')
            elif c.g[y][x]=='w': c.p(x,y,'¤')
    for _ in range(7):
        x,y=rnd.randrange(1,N-1),rnd.randrange(1,N-1)
        if c.g[y][x]=='.': c.p(x,y,'?' if rnd.random()<0.5 else '!')
    c.outline()
    Pc={k:mix(v,'#3a1a52',0.38) for k,v in P.items()}
    Pc.update({'o':'#120818','!':'#2a0e3e','?':'#c45cff','¤':'#ffd6ff'})
    return c.rows(),Pc
