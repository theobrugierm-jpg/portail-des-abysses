from eng import C,ell
def face(c):
    ell(c,12,9.8,7,6.4,'s');c.r(16,8,19,14,'S');ell(c,12,9.8,6,5.4,'s')
    c.row(15,10,14,'s');c.row(15,13,14,'S')
def eyes(c,glasses=False):
    for x0 in (8,14):
        c.r(x0,11,x0+1,13,'e');c.p(x0,11,'w')
    c.p(7,14,'m');c.p(17,14,'m');c.p(12,14,'S')
    if glasses:
        for x0 in (7,13):
            c.row(10,x0,x0+3,'L');c.row(14,x0,x0+3,'L');c.r(x0,10,x0,14,'L');c.r(x0+3,10,x0+3,14,'L')
            c.r(x0+1,11,x0+2,13,'e');c.p(x0+1,11,'w')
        c.row(11,11,12,'L')
def hair(c,ribbon=False,ear_quill=False):
    ell(c,12,5.6,7.4,4.6,'[')
    # mi-longs ondulés : vagues qui alternent sur les côtés
    for y in range(6,19):
        off=(y//2)%2
        c.r(4+off,y,6,y,'[');c.r(18,y,20-off,y,'[')
    c.p(5,19,'[');c.p(19,19,'[')
    c.r(6,6,18,7,'[')
    for x in range(6,19): c.r(x,8,x,9 if x in(7,8,15,16) else 8,'[')
    for (x,y) in [(9,2),(10,2),(8,3),(14,2),(15,2),(16,3),(5,9),(5,13),(19,11),(19,15),(5,17)]: c.p(x,y,']')
    for (x,y) in [(17,4),(7,4),(5,11),(19,13),(5,15),(19,17),(6,18),(18,18)]: c.p(x,y,'{')
    if ribbon:
        c.row(4,5,19,'~');c.p(20,4,'~');c.p(21,3,'~');c.p(21,5,'~')
def robe(c):
    c.r(8,16,16,27,'}');c.r(7,24,7,27,'}');c.r(17,24,17,27,'|');c.r(15,16,17,27,'|');c.r(12,22,12,27,'|')
    c.row(27,7,17,'g')
    c.r(6,16,18,18,'~');c.row(18,6,18,'_');c.r(11,16,13,17,'g');c.p(12,17,'`')
    c.r(8,28,11,30,'L');c.r(13,28,16,30,'L');c.row(28,8,11,'l');c.row(28,13,16,'l')
def tome_chest(c):
    # gros tome serré contre la poitrine, tenu à deux bras
    c.r(8,18,15,24,'~');c.r(8,18,8,24,'_');c.row(24,8,15,'_');c.r(15,19,16,24,'n');c.row(18,9,15,'g');c.p(12,21,'g');c.p(11,21,'g');c.p(12,20,'g');c.p(12,22,'g')
    c.r(5,17,7,21,'}');c.r(17,17,19,21,'|');c.r(7,21,9,22,'s');c.r(15,21,18,22,'s')
def tome_open(c):
    c.r(5,17,7,21,'}');c.r(5,22,7,23,'s')
    c.r(17,17,19,20,'|')
    # livre ouvert tenu à droite, pages lumineuses
    c.r(18,19,27,21,'n');c.row(19,18,22,'}');c.row(19,23,27,'}');c.r(22,19,23,21,'N');c.row(22,18,27,'~');c.p(18,22,'_');c.p(27,22,'_')
    c.row(20,19,21,'|');c.row(20,24,26,'|')
    c.r(20,23,25,23,'s')
    c.glow=[(21,17,'`'),(23,16,','),(25,17,'`'),(22,15,','),(24,14,'`')]
def tome_float(c):
    c.r(5,17,7,21,'}');c.r(5,22,7,23,'s')
    c.r(17,17,19,20,'|');c.r(18,20,21,21,'s');c.p(22,19,'`')
    # tome qui flotte à côté d'elle, pages ouvertes
    c.r(22,8,29,13,'~');c.r(23,9,28,11,'n');c.r(25,9,26,12,'N');c.row(13,22,29,'_');c.p(24,10,'|');c.p(27,10,'|')
    c.glow=[(25,6,'`'),(28,7,','),(23,6,','),(26,15,'`'),(24,16,',')]
def build(v):
    c=C(32,32)
    robe(c)
    if v==1: tome_chest(c)
    if v==2: tome_open(c)
    if v==3: tome_float(c)
    face(c);hair(c,ribbon=(v==2))
    eyes(c,glasses=(v==1))
    if v==3:
        # plume derrière l'oreille
        c.p(19,6,'}');c.p(20,5,'}');c.p(21,4,'}');c.p(19,7,'|')
    for x in range(9,16):
        if c.g[16][x] not in '.o' and c.g[15][x] in 'sS': c.p(x,16,'o')
    c.outline()
    for (x,y,col) in getattr(c,'glow',[])+[(2,6,'`'),(1,24,','),(28,26,'`')]: c.p(x,y,col)
    return c.rows()
