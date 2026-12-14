from eng import C,ell
def eye(c,x,y,big=False):
    c.p(x,y,'e');c.p(x,y-1,'e') if big else None
    c.p(x,y-1 if big else y,'w') if False else None
def finish(c,parts=()):
    c.outline()
    for (x,y,col) in parts: c.p(x,y,col)
    return c.rows()
def ecureuil():
    c=C(32,32)
    # queue en panache derrière (à droite)
    ell(c,23,12,6,8,'t');ell(c,22,10,3.6,5.4,'u');ell(c,25,16,4,4,'t');c.r(26,4,28,7,'t');c.p(27,3,'t')
    for (x,y) in [(24,8),(25,11),(21,14),(26,6)]: c.p(x,y,'T')
    # corps assis
    ell(c,15,21,5.5,6.5,'t');ell(c,13,23,3,4.5,'u')
    # tête
    ell(c,11,13,5.5,4.8,'t');c.r(13,7,15,9,'t');c.p(14,6,'t');c.p(10,8,'t');c.p(9,7,'t')
    ell(c,8,15,2.6,2,'u');c.p(6,15,'e')
    c.r(9,12,10,13,'e');c.p(9,12,'w')
    c.p(7,16,'m')
    # pattes + gland
    c.r(9,19,11,21,'u');ell(c,8,20,1.6,2,'l');c.r(7,17,9,18,'L');c.p(8,16,'L')
    c.r(12,27,14,28,'T');c.r(16,27,18,28,'T')
    return finish(c,[(4,5,'E'),(28,24,'F')])
def herisson():
    c=C(32,32)
    # piquants
    ell(c,17,20,10,7.5,'L')
    for x in range(8,28,2):
        y=13+abs(x-17)//3
        c.p(x,y-2,'L');c.p(x+1,y-1,'L')
    for (x,y) in [(12,16),(16,14),(20,15),(24,18),(14,20),(19,19),(23,22),(10,21),(17,24)]: c.p(x,y,'l');c.p(x+1,y-1,'a')
    # visage
    ell(c,9,22,5,4,'u');c.r(3,22,5,24,'u');c.p(2,23,'e');c.p(3,22,'e')
    c.r(8,20,9,21,'e');c.p(8,20,'w');c.p(10,23,'m')
    c.r(8,27,10,28,'T');c.r(20,27,22,28,'T');c.r(13,27,15,28,'T')
    # une pomme piquée sur le dos
    ell(c,21,11,2.4,2.4,'D');c.p(21,8,'T');c.p(22,8,'F');c.p(20,10,'m')
    return finish(c,[(28,8,'F'),(3,14,'E')])
def grenouille():
    c=C(32,32)
    ell(c,17,22,9,6,'0');ell(c,15,24,6,3.5,':')
    ell(c,12,15,7,5.5,'0');ell(c,9,11,3,3,'0');ell(c,16,11,3,3,'0')
    c.r(8,10,10,12,'w');c.r(15,10,17,12,'w');c.r(8,11,9,12,'e');c.r(15,11,16,12,'e')
    c.row(17,7,15,'6');c.p(6,16,'6');c.p(16,16,'6')
    for (x,y) in [(20,18),(23,21),(19,22),(24,24),(14,13)]: c.p(x,y,'6')
    # pattes
    ell(c,24,26,4,3,'0');c.r(4,26,9,28,'0');c.r(3,28,9,28,'6');c.r(20,28,28,28,'6')
    # nénuphar sur la tête
    c.r(10,7,15,8,'F');c.p(12,6,'D');c.p(13,6,'w')
    return finish(c,[(27,10,'p'),(4,8,'i'),(29,16,'i')])
def renard():
    c=C(32,32)
    # queue
    ell(c,25,15,4,7,'c');c.r(26,6,28,9,'w');c.p(27,5,'w');c.p(24,9,'k')
    # corps
    ell(c,17,20,8,5,'c');ell(c,14,22,5,3,'w')
    # tête
    ell(c,9,15,5.5,4.5,'c');c.r(2,16,6,18,'c');c.r(2,17,6,18,'w');c.p(1,17,'e')
    c.r(6,8,8,11,'c');c.r(11,8,13,11,'c');c.p(7,9,'e');c.p(12,9,'e');c.p(6,7,'c');c.p(12,7,'c')
    c.r(7,14,8,15,'e');c.p(7,14,'M')
    c.r(9,17,11,19,'w')
    # pattes (bout noir)
    for x in (10,14,20,23): c.r(x,25,x+1,27,'c');c.r(x,28,x+1,28,'e')
    # braises : renard de feu
    return finish(c,[(29,4,'f'),(23,3,'y'),(30,12,'f')])
def hibou():
    c=C(32,32)
    # branche
    c.r(2,25,29,27,'l');c.row(25,2,29,'u');c.row(27,2,29,'L');c.p(28,24,'F');c.p(29,23,'F');c.p(4,24,'F')
    ell(c,16,16,8,9.5,'!');ell(c,16,19,5,6,'^')
    for (x,y) in [(14,17),(17,19),(15,21),(18,23),(13,22)]: c.p(x,y,'?')
    # aigrettes
    c.r(8,5,10,8,'!');c.r(22,5,24,8,'!');c.p(8,4,'!');c.p(24,4,'!')
    # disques des yeux
    ell(c,12,12,3.3,3.3,'=');ell(c,20,12,3.3,3.3,'=')
    c.r(11,11,13,13,'M');c.r(19,11,21,13,'M');c.r(12,11,12,13,'e');c.r(20,11,20,13,'e');c.p(11,11,'w');c.p(19,11,'w')
    c.r(15,14,17,15,'g');c.p(16,16,'G')
    # ailes
    c.r(7,13,9,22,'?');c.r(23,13,25,22,'?')
    c.r(13,24,14,25,'M');c.r(18,24,19,25,'M')
    return finish(c,[(3,5,'+'),(28,9,'='),(27,3,'+')])
def scarabee():
    c=C(32,32)
    # carapace et abdomen lumineux
    ell(c,18,18,8,6.5,'8');ell(c,18,17,6,4.5,'7');c.r(18,12,18,23,'8')
    c.p(15,14,'^');c.p(21,14,'^');c.p(14,15,'^')
    ell(c,25,21,3.6,3.2,'@')
    # tête + corne
    ell(c,9,18,4,3.5,'8');c.r(3,13,5,17,'8');c.r(2,11,4,13,'8');c.p(1,10,'8')
    c.r(7,16,8,17,'9');c.p(7,16,'w')
    # pattes
    for x in (10,15,20): c.p(x,24,'e');c.p(x-1,25,'e');c.p(x-1,26,'e')
    # antennes
    c.p(10,14,'e');c.p(11,13,'e');c.p(12,12,'e')
    return finish(c,[(29,14,'@'),(26,11,'&'),(30,24,'&'),(24,27,'@')])
def sanglier(v):
    c=C(48,48)
    cols=('L','l',')') if v==1 else ('A','a','#')
    b,l,d=cols
    # corps massif
    ell(c,27,27,17,11,b);ell(c,27,33,14,5,d)
    # crinière/dos
    for x in range(14,42,2): c.r(x,15-(1 if x%4 else 0),x+1,18,d)
    # tête
    ell(c,13,27,10,8.5,b);c.r(2,28,8,35,b);ell(c,4,32,3.5,3.2,'S');c.p(3,31,'e');c.p(5,31,'e')
    c.r(9,17,12,21,b);c.p(9,16,b);c.r(10,18,11,20,'S')  # oreille
    c.r(11,24,13,25,'e');c.p(11,24,'M') if v==2 else c.p(11,24,'D')
    c.row(22,10,14,d)
    # défenses
    c.r(7,33,8,35,'n');c.r(6,30,7,33,'n');c.p(6,29,'n');c.r(10,34,11,36,'n');c.r(9,31,10,34,'n');c.p(9,30,'n')
    # pattes
    for x in (12,18,32,38): c.r(x,36,x+3,42,b);c.r(x,43,x+3,44,'e')
    # queue
    c.p(44,24,d);c.p(45,23,d);c.p(46,22,d)
    for (x,y) in [(20,26),(28,24),(35,28),(24,31),(31,30)]: c.p(x,y,l)
    if v==1:
        # dos moussu avec champignons et fougères
        ell(c,29,16,13,4,'F');c.r(17,15,41,18,'Q')
        for (x,y) in [(18,15),(22,14),(27,13),(31,13),(36,14),(40,15),(25,15),(33,15)]: c.p(x,y,'E')
        for mx in (21,33):
            c.r(mx-2,9,mx+2,11,'D');c.p(mx-1,9,'w');c.p(mx+1,10,'w');c.r(mx,12,mx,13,'n')
        c.r(27,7,27,12,'F');c.p(26,8,'F');c.p(28,9,'F');c.p(26,10,'F');c.p(28,11,'F')
        parts=[(44,10,'F'),(4,14,'E'),(46,30,'F')]
    else:
        # vieux sanglier de pierre : plaques de roche, cicatrices, runes ambrées
        for (x0,y0) in [(18,15),(25,13),(32,13),(38,15)]:
            c.r(x0,y0,x0+5,y0+3,'A');c.row(y0,x0,x0+5,'a');c.p(x0+2,y0+1,'M')
        c.r(5,23,9,24,'A');c.row(23,5,9,'a')
        c.p(16,22,'S');c.p(17,23,'S');c.p(18,24,'S')
        parts=[(44,10,'E'),(4,14,'F'),(46,30,'E')]
    return finish(c,parts)
def build(n):
    return {'ecu':ecureuil,'her':herisson,'gre':grenouille,'ren':renard,'hib':hibou,'sca':scarabee}[n]() if n in('ecu','her','gre','ren','hib','sca') else sanglier(int(n[-1]))
