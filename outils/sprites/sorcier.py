from eng import C,ell
def face(c):
    ell(c,12,9.8,7,6.4,'s');c.r(16,8,19,14,'S');ell(c,12,9.8,6,5.4,'s')
    c.row(15,10,14,'s');c.row(15,13,14,'S')
def eyes(c):
    for x0 in (8,14):
        c.r(x0,11,x0+1,13,'e');c.p(x0,11,'w')
    c.p(9,10,'3');c.p(10,10,'3');c.p(14,10,'3');c.p(15,10,'3')
    c.p(7,13,'m');c.p(17,13,'m');c.p(12,13,'S')
def beard(c,level=1):
    # moustache fine + collier de barbe léger
    c.row(14,10,11,'3');c.row(14,13,14,'3');c.p(12,14,'s')
    c.p(12,15,'3')
def hair(c):
    ell(c,12,5.8,8,4.8,'1')
    c.r(4,6,5,10,'1');c.r(19,6,20,10,'1');c.r(5,11,5,13,'1');c.r(19,11,19,13,'1');c.p(6,14,'1');c.p(18,14,'1')
    c.r(6,6,18,8,'1')
    c.p(3,5,'1');c.p(21,5,'1');c.p(4,4,'1');c.p(20,4,'1');c.p(9,1,'1');c.p(15,1,'1')
    # mèche ondulée sur le front, raie au milieu
    for x in range(6,19):
        d=[8,9,9,8,8,7,7,7,8,8,9,9,8][x-6]; c.r(x,7,x,d,'1')
    c.p(12,3,'3');c.p(12,4,'3');c.p(12,5,'3')
    for (x,y) in [(9,2),(10,2),(8,3),(14,2),(15,2),(16,3),(5,8),(19,9)]: c.p(x,y,'2')
    for (x,y) in [(4,10),(20,10),(17,4),(7,4)]: c.p(x,y,'3')
def robe(c):
    c.r(8,17,16,27,'7');c.r(7,24,7,27,'7');c.r(17,24,17,27,'7');c.r(15,17,17,27,'8');c.r(12,22,12,27,'8')
    c.row(27,7,17,'9');c.row(21,8,16,'%');c.p(12,21,'4')
    c.r(8,28,11,30,'L');c.r(13,28,16,30,'L');c.row(28,8,11,'l');c.row(28,13,16,'l')
def arms(c,cheese_left=True):
    c.r(5,17,7,21,'7');c.p(5,19,'8');c.row(21,5,7,'9');c.r(5,22,7,23,'s')
    if cheese_left:
        # part de fromage dans la main gauche
        c.r(1,20,5,23,'4');c.p(1,20,'.');c.p(2,20,'.');c.p(1,21,'.');c.row(23,1,5,'5');c.p(3,21,'5');c.p(4,22,'5');c.p(5,20,'2')
    c.r(17,17,19,20,'7');c.p(17,17,'8');c.row(20,17,19,'9');c.r(18,20,24,21,'s');c.row(21,19,24,'S')
def staff(c,top='crystal'):
    for y in range(6,30): c.p(22,y,'t');c.p(23,y,'T')
    if top=='crystal':
        c.r(21,4,24,5,'T');c.r(22,1,23,4,'9');c.p(22,1,'i');c.p(22,0,'&')
    if top=='cheese':
        c.r(20,2,25,5,'4');c.p(20,2,'.');c.p(21,2,'.');c.p(20,3,'.');c.row(5,20,25,'5');c.p(22,3,'5');c.p(24,4,'5');c.p(25,2,'2')
        c.r(22,6,23,6,'%')
def hat(c):
    # chapeau pointu de sorcier avec éclair
    c.r(3,6,21,7,'8');c.row(6,4,20,'7')
    ell(c,12,3,5.5,3,'7')
    c.r(10,0,14,2,'7');c.r(12,0,13,0,'7')
    c.row(5,6,18,'%');c.p(12,1,'@');c.p(13,2,'@');c.p(11,3,'@');c.p(12,3,'@');c.p(11,4,'@')
def build(v):
    c=C(32,32)
    staff(c,'cheese' if v==3 else 'crystal')
    robe(c);arms(c,cheese_left=(v!=3))
    face(c);hair(c)
    if v==2: hat(c)
    eyes(c);beard(c,1)
    if v==2:
        # meule de fromage à la ceinture
        ell(c,15,23.5,2.2,2.2,'4');c.p(15,23,'5');c.p(14,24,'5');c.p(16,22,'2')
    if v==1:
        c.r(9,17,15,17,'9')  # col
    if v==3:
        c.r(3,20,5,22,'s');c.r(4,22,5,23,'s')
        c.r(9,17,15,17,'9')
    for (x,y,col) in [(26,3,'@'),(19,1,'&'),(27,9,'&'),(1,14,'@')]: c.p(x,y,col)
    for x in range(9,16):
        if c.g[17][x] not in '.o' and c.g[16][x] in 'sS13': pass
    c.outline()
    return c.rows()
