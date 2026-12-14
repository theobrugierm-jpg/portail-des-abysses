from eng import C,ell
def head(c,band=False,plaster=False):
    ell(c,12,9.5,7.2,6.6,'s');c.r(16,8,19,14,'S');ell(c,12,9.5,6.2,5.6,'s')
    c.row(15,10,14,'s');c.row(15,13,14,'S')
    ell(c,12,5.5,8,4.6,'H')
    for (x,y) in [(6,1),(7,0),(9,1),(10,0),(13,0),(14,1),(16,0),(17,1),(19,2),(4,4),(3,3),(20,4),(21,3),(5,2),(18,1)]: c.p(x,y,'H')
    c.r(4,6,5,13,'H');c.r(19,6,20,13,'H');c.p(5,14,'H');c.p(19,14,'H')
    for x in range(6,19):
        d=[9,9,8,7,8,9,8,7,8,9,8,7,9][x-6]; c.r(x,7,x,d,'H')
    for (x,y) in [(8,3),(9,3),(10,2),(11,2),(9,4),(7,5),(14,2),(15,3)]: c.p(x,y,'h')
    for (x,y) in [(17,5),(18,6),(18,7),(16,4),(19,9),(19,10),(20,11),(4,10),(5,11)]: c.p(x,y,'x')
    if band:
        c.row(6,4,20,'R');c.row(7,5,19,'R');c.p(12,6,'r');c.p(13,6,'r')
        c.p(3,7,'R');c.p(2,8,'R');c.p(2,9,'r');c.p(1,9,'R')
    for x0 in (8,14):
        c.r(x0,11,x0+1,13,'e');c.p(x0,11,'w')
    c.p(9,10,'x');c.p(10,10,'x');c.p(14,10,'x');c.p(15,10,'x')
    c.p(7,13,'m');c.p(17,13,'m');c.p(12,14,'S')
    if plaster: c.row(13,15,17,'n');c.p(16,12,'n');c.p(16,14,'n');c.p(16,13,'N')
def legs(c):
    c.r(9,26,11,27,'n');c.r(13,26,15,27,'n');c.p(11,27,'N');c.p(15,27,'N')
    c.r(8,28,11,30,'L');c.r(13,28,16,30,'L');c.row(28,8,11,'l');c.row(28,13,16,'l')
def tunic(c):
    c.r(8,22,16,25,'r');c.p(7,25,'r');c.p(17,25,'r');c.r(15,22,17,25,'R');c.r(12,23,12,25,'R')
    c.r(8,16,16,21,'r');c.r(15,16,16,21,'R')
def arms(c,left=True):
    if left: c.r(5,16,7,21,'r');c.p(5,18,'R');c.p(5,19,'R');c.r(5,22,7,23,'s');c.row(23,5,7,'S')
    c.r(17,16,19,20,'r');c.r(19,21,20,21,'r')
def wsword(c,big=False,top=6):
    xs=(21,25) if big else (22,24)
    for y in range(top,21):
        for x in range(xs[0],xs[1]+1): c.p(x,y,'t')
        c.p(xs[0],y,'u');c.p(xs[1],y,'T')
        if y%5==0: c.p(xs[0]+1,y,'T')   # noeuds du bois
    c.row(top-1,xs[0]+1,xs[1]-1,'t');c.p(xs[0]+1,top-1,'u')
    c.row(21,19 if not big else 18,27 if not big else 28,'T');c.row(21,20 if not big else 19,26 if not big else 27,'t')
    for y in range(22,27): c.p(22,y,'n');c.p(23,y,'N' if y%2 else 'n');c.p(24,y,'N')
    c.r(22,27,24,27,'T')
    c.r(20,23,25,24,'s');c.row(24,21,25,'S')
def planks(c):
    for y in range(16,21):
        for x in range(8,17): c.p(x,y,'u' if x in(8,9) else 'T' if x in (11,14) else 't')
    c.row(16,8,16,'u');c.row(21,8,16,'n');c.p(12,21,'N')
    c.p(10,18,'T');c.p(15,17,'T')
def build(v):
    c=C(32,32)
    if v==1:
        wsword(c,top=7);legs(c);tunic(c);planks(c);arms(c);head(c,plaster=True)
    if v==2:
        wsword(c,top=6);legs(c);tunic(c);planks(c);arms(c,left=False)
        # épaulettes bois
        c.r(16,15,19,17,'t');c.row(15,16,19,'u');c.row(17,16,19,'T')
        # bouclier rond en planches avec flamme peinte
        ell(c,5,20,4.6,5.4,'t')
        for y in range(14,27):
            for x in (3,7): 
                if c.g[y][x]=='t': c.p(x,y,'T')
        ell(c,5,20,4.6,5.4,'o') if False else None
        for (x,y) in [(5,18),(4,19),(5,19),(6,19),(4,20),(5,20),(6,20),(5,21)]: c.p(x,y,'r')
        c.p(5,17,'f');c.p(5,20,'y')
        for (x,y) in [(1,18),(1,19),(1,20),(1,21),(1,22),(2,16),(2,24)]: c.p(x,y,'u')
        head(c)
        # petit casque bol en bois
        ell(c,12,3.6,7,3,'t');c.row(6,5,19,'T');c.row(1,10,14,'u');c.p(8,2,'u');c.p(9,2,'u');c.p(12,0,'T');c.p(12,1,'T');c.p(12,2,'T')
    if v==3:
        wsword(c,big=True,top=2);legs(c);tunic(c);arms(c)
        # plastron bois en diagonale + sangle cuir
        planks(c)
        for i in range(6): c.p(9+i,16+i,'L');c.p(10+i,16+i,'l')
        c.r(16,15,19,17,'t');c.row(15,16,19,'u');c.row(17,16,19,'T')
        head(c,band=True)
    # braises (animées: f<->y)
    for (x,y,col) in ([(26,9,'f'),(27,6,'y'),(20,4,'f')] if v!=2 else [(26,8,'f'),(20,3,'y')]) if v!=1 else [(26,10,'f'),(21,4,'y')]: c.p(x,y,col)
    for x in range(9,16):
        if c.g[16][x] not in '.o' and c.g[15][x] in 'sS': c.p(x,16,'o')
    c.outline()
    # les braises flottantes ne doivent pas être contourées: retirer contour isolé
    return c.rows()
