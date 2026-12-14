from eng import C,ell
def face(c):
    ell(c,12,9.8,7,6.4,'s');c.r(16,8,19,14,'S');ell(c,12,9.8,6,5.4,'s')
    c.row(15,10,14,'s');c.row(15,13,14,'S')
def eyes(c,mask=False):
    for x0 in (8,14):
        c.r(x0,11,x0+1,13,'e');c.p(x0,11,'w')
    # sourcils malicieux
    c.p(8,10,')');c.p(9,10,')');c.p(15,10,')');c.p(16,10,')')
    if not mask:
        c.p(7,13,'m');c.p(17,13,'m');c.p(12,14,'S');c.p(13,15,'S')   # sourire en coin
def hair(c):
    ell(c,12,5.8,7.8,4.6,'<')
    c.r(4,6,5,11,'<');c.r(19,6,20,11,'<')
    c.r(6,6,18,7,'<')
    for x in range(6,19): c.r(x,8,x,8 if x%3 else 9,'<')
    c.p(12,2,')');c.p(12,3,')');c.p(12,4,')')   # raie au milieu
    for (x,y) in [(9,2),(10,2),(8,3),(14,2),(15,2),(16,3),(5,8),(19,8)]: c.p(x,y,'>')
    for (x,y) in [(17,4),(18,6),(7,4),(4,10),(20,10)]: c.p(x,y,')')
def braids(c,length=22):
    for side in (3,20):
        for y in range(10,length):
            c.p(side,y,'<' if y%2 else '>');c.p(side+1,y,'>' if y%2 else '<')
        c.row(length,side,side+1,'*');c.p(side,length+1,')');c.p(side+1,length+1,'<')
def body(c,hoodcollar=True):
    c.r(8,16,16,25,'!');c.r(15,16,17,25,'?');c.r(12,22,12,25,'?')
    c.p(7,25,'!');c.p(17,25,'?')
    c.row(21,8,16,'L');c.p(11,21,'g')
    c.r(9,26,11,27,'?');c.r(13,26,15,27,'?')
    c.r(8,28,11,30,'L');c.r(13,28,16,30,'L');c.row(28,8,11,'l');c.row(28,13,16,'l')
    if hoodcollar:
        c.r(6,15,18,17,'^');c.row(17,6,18,'!');c.p(12,17,'*')
def arms(c):
    c.r(5,17,7,21,'!');c.p(5,19,'?');c.r(5,22,7,23,'s');c.row(23,5,7,'S')
    c.r(17,17,19,20,'!');c.r(18,20,25,21,'s');c.row(21,19,25,'S')
def dagger(c,x=21,wood=False,length=6):
    b,bl,bd=('t','u','T') if wood else ('a','W','A')
    for y in range(19-length,19): c.p(x,y,bl);c.p(x+1,y,bd)
    c.p(x,19-length-1,bl)
    c.row(19,x-1,x+2,'L' if wood else 'G');c.r(x,20,x+1,21,'L')
def build(v):
    c=C(32,32)
    if v==3:
        # capuche relevée (derrière la tête)
        ell(c,12,7,9.2,7.4,'!');c.r(4,9,20,17,'!');c.r(17,6,21,17,'?')
    body(c,hoodcollar=(v!=3));arms(c)
    if v==1: dagger(c,x=23,length=4)   # petit couteau
    if v==2: dagger(c,x=23,length=7)
    if v==3:
        dagger(c,x=23,wood=True,length=6)
        # 2e dague en bois, prise inversée main gauche
        c.r(5,24,6,28,'t');c.p(5,24,'u');c.p(5,29,'u');c.p(6,28,'T');c.row(23,4,7,'T')
    face(c)
    if v!=3: hair(c)
    else:
        ell(c,12,5.2,7.6,3.6,'<');c.r(5,7,19,8,'<');c.p(9,9,'<');c.p(15,9,'<')
        for (x,y) in [(9,3),(10,3),(14,3)]: c.p(x,y,'>')
        # bord de capuche
        ell(c,12,4.5,8.8,4.2,'^') if False else None
        for y in range(4,17):
            for x in range(3,22):
                if c.g[y][x]=='!' and any(c.g[y+dy][x+dx] in 's<S' for dx,dy in((1,0),(-1,0),(0,1),(0,-1))): c.p(x,y,'^')
    braids(c,length=21 if v!=3 else 22)
    eyes(c,mask=(v==2))
    if v==2:
        # foulard masque sur le nez et la bouche
        c.r(6,13,18,16,'?');c.row(13,6,18,'!');c.p(11,15,'!');c.p(19,14,'?');c.r(19,15,21,16,'?')
    if v==1:
        # bourse dérobée
        c.r(14,22,16,24,'l');c.row(22,14,16,'L');c.p(15,23,'g')
    for (x,y,col) in [(25,8,'+'),(2,6,'='),(26,15,'=')]: c.p(x,y,col)
    for x in range(9,16):
        if c.g[16][x] not in '.o' and c.g[15][x] in 'sS': c.p(x,16,'o')
    c.outline()
    return c.rows()
