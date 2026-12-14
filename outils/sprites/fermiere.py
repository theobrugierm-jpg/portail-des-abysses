from eng import C,ell
def face(c):
    ell(c,12,9.8,7,6.4,'s');c.r(16,8,19,14,'S');ell(c,12,9.8,6,5.4,'s')
    c.row(15,10,14,'s');c.row(15,13,14,'S')
def eyes(c):
    # yeux en amande : 2x2, trait de cils qui s'étire vers l'extérieur
    c.r(8,12,9,13,'e');c.p(8,12,'w');c.row(11,7,9,'Y')
    c.r(14,12,15,13,'e');c.p(14,12,'w');c.row(11,14,16,'Y')
    c.p(9,10,'K');c.p(10,10,'K');c.p(14,10,'K');c.p(15,10,'K')
    c.p(7,14,'m');c.p(17,14,'m');c.p(12,14,'S')
def hair(c,mode):
    ell(c,12,6,7.8,4.8,'K')
    if mode!='tails':
        c.r(4,7,6,17,'K');c.r(18,7,20,17,'K');c.p(4,18,'K');c.p(20,18,'K');c.p(6,18,'K')
    else:
        c.r(4,7,6,12,'K');c.r(18,7,20,12,'K')
        c.r(3,13,5,18,'K');c.r(19,13,21,18,'K');c.row(13,3,5,'D');c.row(13,19,21,'D')
    c.r(6,6,18,8,'K')
    for x in (7,10,13,16): c.p(x,9,'K')   # frange droite, mèches
    for (x,y) in [(8,3),(9,2),(10,2),(11,2),(12,2),(13,3),(7,4),(5,9),(5,12),(19,10)]: c.p(x,y,'Z')
    for (x,y) in [(18,5),(19,7),(20,12),(20,15),(4,14)]: c.p(x,y,'Y')
def dress(c,apron=True):
    c.r(8,16,16,25,'O');c.p(7,24,'O');c.p(7,25,'O');c.p(17,24,'O');c.p(17,25,'O');c.r(15,16,17,25,'Q')
    if apron: c.r(9,19,14,25,'n');c.r(14,19,14,25,'N');c.row(19,8,16,'N');c.p(10,21,'F');c.p(13,23,'F')
    c.r(9,26,11,27,'s');c.r(13,26,15,27,'S')
    c.r(8,28,11,30,'L');c.r(13,28,16,30,'L');c.row(28,8,11,'l');c.row(28,13,16,'l')
def arms(c):
    c.r(5,16,7,20,'O');c.p(5,18,'Q');c.r(5,21,7,22,'s');c.row(22,5,7,'S')
    c.r(17,16,19,19,'O');c.r(18,20,24,21,'s');c.row(21,19,24,'S')
def hatchet(c,big=False):
    for y in range(8 if big else 11,29): c.p(22,y,'t');c.p(23,y,'T')
    if big:
        c.r(24,7,28,12,'a');c.r(27,6,28,13,'a');c.row(6,27,28,'W');c.r(28,7,28,12,'W');c.r(24,11,26,12,'A');c.r(21,8,24,10,'A');c.p(21,8,'a')
    else:
        c.r(24,10,26,13,'a');c.r(26,9,26,14,'W');c.r(24,13,25,13,'A');c.r(21,11,24,12,'A')
def fork(c):
    for y in range(4,29): c.p(22,y,'t');c.p(23,y,'T')
    c.row(4,20,25,'T');c.row(5,20,25,'t')
    for x in (20,22,25): c.r(x,0,x,4,'u')
    c.r(23,1,23,3,'u')
def build(v):
    c=C(32,32)
    if v==1: hatchet(c)
    if v==2: fork(c)
    if v==3: hatchet(c,big=True)
    dress(c,apron=(v!=3));arms(c)
    if v==3: c.row(19,8,16,'L');c.p(12,19,'g');c.r(5,16,7,17,'s')
    face(c);hair(c,'tails' if v==3 else 'down');eyes(c)
    if v==2:
        # foulard à fleurs noué derrière, cheveux visibles dessous
        ell(c,12,5.2,8.2,4.4,'D');c.row(8,5,19,'D');c.r(4,6,5,8,'D');c.r(19,6,20,8,'D')
        for (x,y) in [(8,3),(12,2),(16,4),(10,6),(14,6),(6,6),(18,7)]: c.p(x,y,'M')
        c.r(20,8,22,9,'D');c.p(22,10,'D');c.p(21,10,'D')
        for x in (7,10,13,16): c.p(x,9,'K')
    if v==1:
        c.p(6,7,'M');c.p(5,7,'D');c.p(6,6,'D');c.p(7,7,'D');c.p(6,8,'D')   # fleur dans les cheveux
    # feuilles animées
    for (x,y,col) in [(27,16,'F'),(19,4,'E'),(2,22,'F')]: c.p(x,y,col)
    for x in range(9,16):
        if c.g[16][x] not in '.o' and c.g[15][x] in 'sSD': c.p(x,16,'o')
    c.outline()
    return c.rows()
