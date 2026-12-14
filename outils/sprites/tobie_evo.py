from eng import C,ell
from tobie import head,legs,tunic,arms
def msword(c,x0,x1,top,flames=False):
    for y in range(top,21):
        for x in range(x0,x1+1): c.p(x,y,'b')
        c.p(x0,y,'W');c.p(x1,y,'B')
        if x1-x0>=3: c.p(x1-1,y,'B')
    c.row(top-1,x0+1,x1-1,'b');c.p(x0+1,top-2,'W') if x1-x0>=3 else None
    c.row(21,x0-3,x1+3,'g');c.p(x0-3,21,'G');c.p(x1+3,21,'G')
    for y in range(22,27): c.p(22,y,'l');c.p(23,y,'L');c.p(24,y,'L') if x1>=25 else None
    c.r(22,27,24,27,'g')
    c.r(20,23,25,24,'s');c.row(24,21,25,'S')
    if flames:
        for (x,y,col) in [(x1+1,12,'f'),(x1+1,11,'y'),(x0-1,15,'f'),(x0-1,9,'y'),(x1+1,7,'f'),(x0+1,14,'f'),(x0+1,15,'y'),(x0+1,9,'f')]: c.p(x,y,col)
def leather(c):
    for y in range(16,21):
        for x in range(8,17): c.p(x,y,'l')
    c.r(15,16,16,20,'L');c.row(16,8,16,'L');c.p(10,18,'L');c.p(13,18,'L')
    c.row(21,8,16,'L');c.p(12,21,'g');c.p(11,21,'G')
    for i in range(5): c.p(9+i,16+i,'L')   # sangle
def scarf(c):
    c.r(8,16,16,17,'h');c.row(17,8,16,'H');c.r(6,16,7,19,'h');c.p(6,20,'H');c.p(7,19,'H')
def legs_greaves(c):
    c.r(9,26,11,27,'a');c.r(13,26,15,27,'a');c.p(11,26,'A');c.p(15,26,'A');c.p(9,26,'W');c.p(13,26,'W')
    c.r(8,28,11,30,'L');c.r(13,28,16,30,'L');c.row(28,8,11,'l');c.row(28,13,16,'l')
def steel(c):
    c.r(8,16,16,21,'a');c.r(9,17,10,20,'W');c.r(15,17,16,21,'A');c.row(21,8,16,'g');c.p(12,21,'G')
    c.p(12,18,'r');c.r(11,19,13,19,'r');c.p(12,20,'r')
    c.r(16,15,19,17,'a');c.row(15,16,19,'W');c.row(17,16,19,'A')   # une épaulière
def cape(c):
    c.r(4,15,7,27,'x');c.r(17,18,19,27,'x');c.p(3,25,'x');c.p(3,26,'x');c.p(20,26,'x');c.r(5,16,5,26,'R')
def build(level):
    c=C(32,32)
    if level==2:
        msword(c,22,24,7)
        legs(c);tunic(c);leather(c);arms(c);head(c);scarf(c)
        c.p(17,13,'S')   # petite cicatrice à la place du pansement
        ember=[(26,10,'f'),(21,4,'y')]
    if level==3:
        cape(c)
        msword(c,21,25,3,flames=True)
        legs_greaves(c);tunic(c);steel(c);arms(c);head(c)
        ember=[(27,5,'y'),(19,2,'f'),(28,14,'f')]
    for x in range(9,16):
        if c.g[16][x] not in '.o' and c.g[15][x] in 'sS': c.p(x,16,'o')
    c.outline()
    for (x,y,col) in ember: c.p(x,y,col)
    return c.rows()
