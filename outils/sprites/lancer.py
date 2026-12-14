from eng import C,ell
def face(c):
    ell(c,12,9.5,7.2,6.6,'s');c.r(16,8,19,14,'S');ell(c,12,9.5,6.2,5.6,'s')
    c.row(15,10,14,'s');c.row(15,13,14,'S')
def eyes(c,brow='J'):
    for x0 in (8,14):
        c.r(x0,11,x0+1,13,'e');c.p(x0,11,'w')
    c.p(9,10,brow);c.p(10,10,brow);c.p(14,10,brow);c.p(15,10,brow)
    c.p(7,13,'m');c.p(17,13,'m');c.p(12,14,'S')
def hair_part(c):
    ell(c,12,5.6,7.8,4.4,'C')
    c.r(4,6,5,11,'C');c.r(19,6,20,11,'C')
    for x in range(6,19):
        c.r(x,6,x,8 if x>=10 else 7,'C')
    c.r(9,7,9,7,'C')
    for y in range(2,6): c.p(9,y,'J')
    for (x,y) in [(11,2),(12,2),(13,2),(14,2),(15,3),(16,3),(11,3),(7,3),(6,4)]: c.p(x,y,'j')
    for (x,y) in [(17,4),(18,5),(19,7),(19,8),(20,9),(17,8),(18,8),(4,9),(5,10)]: c.p(x,y,'J')
def hair_bowl(c):
    ell(c,12,5.6,7.8,4.6,'C')
    c.r(4,6,5,12,'C');c.r(19,6,20,12,'C')
    c.r(5,6,19,8,'C');c.row(8,6,18,'C')
    for (x,y) in [(9,2),(10,2),(11,2),(12,2),(13,2),(14,3),(8,3),(15,3)]: c.p(x,y,'j')
    c.row(8,7,17,'J');c.p(12,8,'C')
    for (x,y) in [(18,5),(19,7),(19,10),(4,10),(20,11)]: c.p(x,y,'J')
def legs(c):
    c.r(9,26,11,27,'n');c.r(13,26,15,27,'n');c.p(11,27,'N');c.p(15,27,'N')
    c.r(8,28,11,30,'L');c.r(13,28,16,30,'L');c.row(28,8,11,'l');c.row(28,13,16,'l')
def tunic(c):
    c.r(8,22,16,25,'v');c.p(7,25,'v');c.p(17,25,'v');c.r(15,22,17,25,'V');c.r(12,23,12,25,'V')
    c.r(8,16,16,21,'v');c.r(15,16,16,21,'V');c.r(9,17,9,20,'q')
    c.row(21,8,16,'L');c.p(12,21,'g')
def spear(c,top=0,pennant=False,bound=False):
    # pointe taillée
    c.p(22,top,'u');c.r(21,top+1,23,top+1,'u');c.r(21,top+2,23,top+4,'t');c.p(21,top+2,'u');c.p(23,top+3,'T');c.p(23,top+4,'T')
    c.p(22,top+5,'T')
    for y in range(top+6,30): c.p(22,y,'t');c.p(23,y,'T')
    if bound: c.r(21,top+5,24,top+6,'n');c.p(24,top+6,'N')
    if pennant:
        c.r(24,top+6,28,top+7,'v');c.r(24,top+8,27,top+8,'v');c.r(24,top+9,25,top+9,'V');c.p(28,top+8,'V');c.p(26,top+9,'V')
        c.row(top+6,24,28,'q')
def arms(c,rolled=False):
    c.r(5,16,7,21,'v');c.p(5,18,'V');c.p(5,19,'V')
    if rolled: c.r(5,19,7,21,'s');c.row(19,5,7,'n')
    c.r(5,22,7,23,'s');c.row(23,5,7,'S')
    c.r(17,16,19,19,'v');c.p(17,16,'V')
    if rolled: c.r(17,18,19,19,'s');c.row(18,17,19,'n')
    c.r(18,20,24,21,'s');c.row(21,19,24,'S')
def build(v):
    c=C(32,32)
    spear(c,top=0 if v!=2 else 1,pennant=(v==3),bound=(v==2))
    legs(c);tunic(c);arms(c,rolled=(v==2))
    face(c)
    if v==3: hair_bowl(c)
    else: hair_part(c)
    eyes(c)
    if v==2:
        # foulard bleu
        c.r(9,16,15,17,'p');c.r(11,18,13,18,'p');c.p(12,19,'p');c.row(17,9,15,'q');c.p(12,18,'q')
        # gourde / goutte breloque
        c.r(14,22,15,23,'p');c.p(14,22,'i')
    if v==3:
        c.r(9,16,15,16,'n');c.p(12,17,'n');c.p(11,16,'N')
        # petite cape
        c.r(4,16,4,24,'V');c.r(3,18,3,24,'V');c.p(3,24,'v')
    if v==1:
        c.p(12,17,'g');c.r(10,16,14,16,'V')
    # gouttes d'eau animées
    for (x,y,col) in [(26,8,'p'),(19,4,'i'),(27,13,'i')] if v!=3 else [(20,3,'p'),(27,14,'i')]: c.p(x,y,col)
    for x in range(9,16):
        if c.g[16][x] not in '.o' and c.g[15][x] in 'sS': c.p(x,16,'o')
    c.outline()
    return c.rows()
