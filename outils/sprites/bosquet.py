# Monstres du Bosquet (donjon 1), redessinés au niveau de détail de la faune d'Erigne (lot 1).
# 6 monstres d'étage en 32x32 + boss Groin-Moussu en 48x48 ; chacun en version sauvage et corrompue.
from eng import C,ell
import random
P={'o':'#1a1012','e':'#1a1012','w':'#ffffff','n':'#2a1a14',
'a':'#b8642e','A':'#7e401c','b':'#ecd2a8','h':'#8a5a2e','H':'#c89a5a','E':'#7fc06a','F':'#4f8a42',
's':'#5a4434','S':'#87705a','K':'#dccbb0','f':'#c8a07a','g':'#9a7458','x':'#c8352b','X':'#7a1d18',
'v':'#5aa04a','V':'#3a7030','y':'#d8e0a0','z':'#2e5a28','l':'#4f9a52','L':'#2f6a3a','p':'#f0a0c0','d':'#3e86c4','D':'#9ccaee',
'j':'#344466','J':'#222c44','k':'#6a8ac8','u':'#e8f060','U':'#fffcc0','m':'#2c2c3a','M':'#18181f','i':'#7ab0ff',
't':'#d86a28','T':'#9a4418','W':'#f2ece0','B':'#2a1a14','q':'#ffb040','Q':'#ff6a20',
'c':'#6e5e4e','C':'#463a30','Z':'#bcae94','P':'#4c3c6e','Y':'#f0c040','N':'#5a3c22',
'1':'#5c4232','2':'#3a281c','3':'#806048','I':'#efe6d2','4':'#5e8e3c','5':'#3c6a2a','6':'#c8352b','7':'#f2eadb','8':'#74b052','9':'#8c8c92'}
def line(c,x0,y0,x1,y1,col,w=1):
    n=max(abs(x1-x0),abs(y1-y0)) or 1
    for i in range(n+1):
        x=round(x0+(x1-x0)*i/n);y=round(y0+(y1-y0)*i/n)
        for dx in range(w):
            for dy in range(w): c.p(x+dx-w//2,y+dy-w//2,col)
def noisetin():   # écureuil roux, Terre
    c=C(32,32)
    ell(c,24,13,6.6,9.4,'A');ell(c,23,13,5.2,8.4,'a');ell(c,21,4.4,3.6,2.2,'a');c.r(17,3,20,5,'a');c.p(17,6,'a')
    for (x,y) in [(25,9),(26,14),(24,18),(22,7),(27,11),(25,20)]: c.p(x,y,'A')
    for (x,y) in [(22,10),(21,15),(23,5)]: c.p(x,y,'b')
    ell(c,15,21,5.6,6.6,'a');ell(c,13,22.5,3,5,'b');c.r(18,17,20,25,'A')
    ell(c,11,12,5,4.4,'a');ell(c,7,14,2.8,2,'b');c.p(5,13,'n');c.p(4,14,'n')
    c.r(9,10,10,11,'e');c.p(9,10,'w');c.p(8,9,'A');c.p(11,9,'A')
    c.r(12,6,14,8,'a');c.p(13,7,'b');c.p(14,5,'A');c.p(15,4,'A');c.p(13,4,'A')     # oreille à pinceau
    ell(c,8,19,2.2,2.4,'H');c.row(17,6,10,'h');c.p(8,16,'h');c.p(7,19,'b')          # noisette
    c.r(9,18,10,19,'A');c.p(10,21,'A');c.p(11,20,'A')
    ell(c,16,27.4,3.6,1.6,'A');c.r(10,28,13,28,'A')
    for (x,y,col) in [(4,4,'E'),(5,5,'F'),(29,26,'E'),(3,26,'F')]: c.p(x,y,col)
    return c
def piquerond():  # hérisson, Terre
    c=C(32,32)
    ell(c,18,20,10,7.4,'s')
    for x in range(9,29,2):
        y=int(20-7.4*(1-((x-18)/10.5)**2)**0.5)
        c.p(x+1,y-1,'s');c.p(x+2,y-2,'K')
    for y in range(15,27,3):                      # piquants : longs traits obliques décalés
        for x in range(10+(y*5)%4,27,4):
            if c.g[y][x]=='s' and c.g[y-2][x+2]=='s': c.p(x,y,'S');c.p(x+1,y-1,'S');c.p(x+2,y-2,'K')
    ell(c,8,22,5,4,'f');ell(c,9,24.5,4,1.6,'g');c.r(2,22,5,24,'f');c.p(1,23,'n');c.p(2,22,'n')
    c.r(7,20,8,21,'e');c.p(7,20,'w');c.p(10,18,'g');c.p(11,18,'g');c.p(10,24,'x')
    for x0 in (7,12,20,25): c.r(x0,27,x0+1,28,'g')
    ell(c,20,11,2.6,2.6,'x');c.p(19,10,'X');c.p(21,12,'X');c.p(19,11,'W');c.p(20,8,'N');c.p(21,8,'E');c.p(22,7,'F')   # pomme piquée
    for (x,y,col) in [(28,8,'E'),(3,14,'F')]: c.p(x,y,col)
    return c
def rainette():   # grenouille, Eau
    c=C(32,32)
    for x in range(32):
        for y in range(27,32): c.p(x,y,'d')
    for (x,y) in [(3,28),(9,29),(16,28),(24,29),(29,28),(12,30),(20,31)]: c.p(x,y,'D')
    ell(c,17,26.5,12,2.6,'l');ell(c,18,27.4,10,1.4,'L');c.r(26,25,28,26,'d')          # nénuphar échancré
    ell(c,23,22.5,4.4,3,'v');ell(c,17,20,8,5.4,'v');ell(c,14,22.5,5,2.6,'y')
    for (x,y) in [(20,16),(23,19),(18,18),(24,22),(16,15)]: c.p(x,y,'z')
    ell(c,11,15,6,4.6,'v');ell(c,8,10.8,2.6,2.6,'v');ell(c,14,10.2,2.6,2.6,'v')
    c.r(7,10,9,11,'Y');c.r(13,9,15,10,'Y');c.p(8,10,'e');c.p(8,11,'e');c.p(14,9,'e');c.p(14,10,'e')
    c.row(17,6,14,'V');c.p(5,16,'V');c.p(15,16,'V');c.p(6,13,'n')
    c.r(9,20,10,24,'v');c.p(8,25,'V');c.p(10,25,'V');c.p(9,25,'v')
    for x in range(20,28,2): c.p(x,25,'V')
    c.r(26,22,27,23,'p');c.p(27,21,'p');c.p(25,23,'W')                               # fleur de nénuphar
    for (x,y) in [(4,6),(28,9)]: c.p(x,y,'D')
    return c
def lucicorne():  # scarabée-luciole, Foudre
    c=C(32,32)
    ell(c,23,19,6.4,4.6,'u');ell(c,24,19,3.6,2.6,'U')
    ell(c,17,16,8.4,5.2,'j');c.row(12,12,22,'k');c.row(13,10,20,'k');line(c,17,11,22,21,'J')
    for (x,y) in [(13,15),(15,17),(19,14),(21,17)]: c.p(x,y,'k')
    ell(c,9,18,3.6,3,'J');c.p(8,17,'U');c.p(7,18,'e')
    for (x,y) in [(7,16),(6,15),(5,14),(5,13),(4,12),(4,11),(4,10),(5,9),(6,8)]: c.p(x,y,'m');c.p(x+1,y,'m') if y>12 else None
    c.p(6,7,'k');c.p(9,15,'m');c.p(10,14,'m')
    for (a,b,cc,d) in [(11,21,9,26),(15,22,14,27),(20,22,22,27)]:
        line(c,a,b,cc,d,'M');c.p(cc-1,d,'M')
    line(c,7,16,3,14,'M');c.p(2,14,'u')
    for (x,y) in [(28,12),(29,13),(28,14),(30,22),(29,23),(26,26),(12,6),(13,5)]: c.p(x,y,'i')
    for (x,y) in [(29,13),(12,5),(30,23)]: c.p(x,y,'U')
    return c
def roussard():   # renard, Feu
    c=C(32,32)
    ell(c,26,15,4.4,7,'t');ell(c,27,17,2.4,4,'T');c.r(25,6,28,9,'W')
    for (x,y,col) in [(26,5,'q'),(27,4,'Q'),(25,4,'q'),(28,5,'Q'),(26,3,'Q'),(27,6,'q')]: c.p(x,y,col)   # queue en flamme
    ell(c,17,20,8,4.6,'t');c.row(16,12,22,'T');ell(c,12,21,3,3.5,'W')
    ell(c,9,14,4.6,3.8,'t');c.r(2,15,6,17,'t');c.r(3,17,8,18,'W');c.p(1,15,'B');c.p(2,15,'B')
    for (x,y) in [(7,8),(7,9),(8,9),(7,10),(8,10),(11,8),(11,9),(12,9),(11,10),(12,10)]: c.p(x,y,'t')
    c.p(7,7,'B');c.p(11,7,'B');c.p(8,10,'B');c.p(12,10,'B')
    c.p(7,13,'q');c.p(6,13,'e');c.p(6,12,'T');c.p(5,12,'T')
    for x0 in (11,14,21,24): c.r(x0,23,x0+1,28,'B');c.r(x0-1,29,x0+1,29,'B')
    ell(c,22,21,2.6,3,'t')
    for (x,y) in [(29,1),(30,10),(23,2),(3,6),(31,24),(18,10)]: c.p(x,y,'q')
    for (x,y) in [(30,2),(4,5)]: c.p(x,y,'Q')
    return c
def hulotte():    # hibou, Ténèbres
    c=C(32,32)
    c.r(3,27,29,28,'N');c.p(2,28,'N');c.p(30,27,'N');c.p(8,29,'N')
    ell(c,16,19,7,8,'c');ell(c,16,21,4.4,5.6,'Z')
    for (x,y) in [(14,18),(17,19),(15,21),(18,22),(14,24),(17,25)]: c.p(x,y,'C')
    ell(c,9,20,2.6,6,'C');ell(c,23,20,2.6,6,'C');c.p(9,17,'P');c.p(23,18,'P');c.p(8,22,'P');c.p(24,23,'P')
    ell(c,16,10,7,5.6,'c');ell(c,13,10,3,3,'Z');ell(c,19,10,3,3,'Z')
    c.r(12,9,14,11,'Y');c.r(18,9,20,11,'Y');c.r(13,9,13,11,'e');c.r(19,9,19,11,'e');c.p(12,9,'w');c.p(18,9,'w')
    c.p(16,12,'H');c.p(16,13,'h')
    for (x,y) in [(10,4),(10,5),(11,5),(9,3),(22,4),(22,5),(21,5),(23,3)]: c.p(x,y,'C')
    c.r(14,26,15,27,'H');c.r(18,26,19,27,'H')
    for (x,y) in [(3,8),(4,9),(28,6),(29,7),(27,14),(5,15)]: c.p(x,y,'P')
    return c
def groin_moussu():  # boss : vieux sanglier moussu, Terre (48x48)
    c=C(48,48)
    c.r(42,22,44,23,'1');c.p(45,21,'1');c.p(45,20,'2')                                  # queue
    ell(c,27,29,16,10,'1');ell(c,27,35,12,3.6,'2');ell(c,24,27,10,6,'3')
    for x in range(13,42,2): c.p(x,19+abs(x-27)//5,'2');c.p(x,18+abs(x-27)//5,'2')      # crinière hérissée
    # couverture de mousse, champignons, fougères
    ell(c,29,20,13,4.6,'4');ell(c,30,22,11,2.4,'5')
    for (x,y) in [(20,19),(25,17),(33,18),(38,20),(28,21),(22,22)]: c.p(x,y,'8')
    for (cx,cy) in [(22,15),(31,13),(38,16)]:
        c.r(cx,cy+1,cx,cy+3,'7');ell(c,cx,cy,2.6,1.4,'6');c.p(cx-1,cy-1,'7');c.p(cx+1,cy,'7')
    for (a,b,cc,d) in [(26,17,25,11),(35,18,36,12),(18,20,16,15)]:
        line(c,a,b,cc,d,'8')
        for k in range(1,5):
            mx=a+(cc-a)*k//5;my=b+(d-b)*k//5;c.p(mx-1,my,'5');c.p(mx+1,my,'8')
    # tête massive
    ell(c,12,29,8.4,7,'1');ell(c,14,26,5,3,'3')
    ell(c,6,32,5,3.6,'3');c.r(2,30,4,34,'3');ell(c,2.6,32,1.8,2.6,'2');c.p(2,31,'n');c.p(2,33,'n');c.row(35,4,9,'2')
    c.r(10,24,12,25,'2');c.p(10,26,'e');c.p(11,26,'x');c.p(9,25,'2')                    # œil mauvais sous le sourcil
    c.r(15,19,17,23,'1');c.p(16,21,'3');c.p(17,19,'2')                                   # oreille
    for (x,y) in [(7,35),(6,34),(5,33),(5,32),(4,31),(4,30),(5,29)]: c.p(x,y,'I')       # défenses
    c.p(9,35,'I');c.p(9,34,'I');c.p(8,33,'I')
    for (x,y) in [(12,32),(15,30),(10,34)]: c.p(x,y,'2')                                  # vieilles cicatrices
    # pattes trapues
    for (x0,col) in [(14,'1'),(20,'2'),(32,'1'),(38,'2')]:
        c.r(x0,36,x0+4,44,col);c.r(x0,45,x0+4,46,'2');c.p(x0+2,46,'n')
    for (x,y,col) in [(4,44,'8'),(44,44,'4'),(28,46,'5'),(2,40,'E'),(46,30,'F')]: c.p(x,y,col)
    return c
MONSTRES=[('noisetin',noisetin),('piquerond',piquerond),('rainette',rainette),('lucicorne',lucicorne),('roussard',roussard),('hulotte',hulotte),('groin_moussu',groin_moussu)]
def mix(h1,h2,t):
    a=[int(h1[i:i+2],16) for i in (1,3,5)];b=[int(h2[i:i+2],16) for i in (1,3,5)]
    return '#'+''.join('%02x'%round(a[k]*(1-t)+b[k]*t) for k in range(3))
def sauvage(nom):
    c=dict(MONSTRES)[nom]();c.outline();return c.rows(),P
def corrompu(nom):
    c=dict(MONSTRES)[nom]();rnd=random.Random(nom);N=c.w
    cells=[(x,y) for y in range(N) for x in range(N) if c.g[y][x] not in '.eowdDlL9N']
    for (x,y) in rnd.sample(cells,max(3,len(cells)//45)):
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
