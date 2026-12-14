# Ormond de Haute-Roche (Seigneur des Cimes) — 48x48, ton sérieux. Sprite séparé de son ours.
# build(1) au bâton runique | build(2) druide des roches | build(3) épaulière de pierre + marteau
# v3 (Théo) : la cinquantaine, ancien guerrier musclé devenu homme du Conseil : manteau de seigneur, chaîne de charge, manches retroussées
# build(1) rouleau scellé | build(2) bâton de charge runique | build(3) épaulière + marteau dans le dos + écharpe
# ours(1) Mâchefer à quatre pattes, grondant | ours(2) Mâchefer dressé, rugissant
from eng import C,ell
P={'o':'#1a1012','s':'#e0b08a','S':'#b67e5c','K':'#8a5a42','e':'#1a1012','w':'#ffffff',
'b':'#cfcac2','B':'#8e8880','W':'#f0ece4','r':'#5e5a56',
'f':'#6b4a30','F':'#46301f','h':'#8f6b47','g':'#46563a','G':'#303c28','j':'#5c7048','l':'#7a5030','L':'#4a3020',
'p':'#8c8c92','P':'#5c5c64','q':'#b8b8be','y':'#e8b840','Y':'#fff0a0',
'u':'#5c3b24','U':'#3a2414','v':'#7d5536','V':'#9a7452','m':'#9c8a78','M':'#6e6052','n':'#140c0a','x':'#7a2a20','X':'#4a1410',
'a':'#a4acb4','A':'#5c646c','c':'#e8e0d0'}
P.update({'b':'#8f877e','B':'#5c544d','W':'#c4bdb2','r':'#3e3834','R':'#a0663e'})
def head(c,v):
    ell(c,24,11,8,8.4,'s');ell(c,27,12,5.5,7.2,'S');ell(c,23.2,10.6,6.6,7.6,'s')
    c.r(14,11,15,15,'s');c.p(14,12,'S');c.p(15,13,'K');c.r(33,11,34,15,'S');c.p(34,12,'K');c.p(33,13,'K')
    for (x,y) in [(21,6),(22,6),(26,6),(27,6)]: c.p(x,y,'S')                 # une seule ride marquée
    if v!=2: c.p(21,3,'w');c.p(22,2,'W');c.p(20,4,'W')
    for (x,y) in [(17,9),(18,9),(19,9),(20,10),(21,10),(22,11),(18,10),(19,10),(20,11)]: c.p(x,y,'r')
    for (x,y) in [(31,9),(30,9),(29,9),(28,10),(27,10),(26,11),(30,10),(29,10),(28,11)]: c.p(x,y,'r')
    c.r(18,12,21,12,'e');c.r(27,12,30,12,'e');c.p(19,12,'w');c.p(28,12,'w');c.p(17,12,'S');c.p(31,12,'S')
    c.r(24,11,24,15,'S');c.p(25,12,'K');c.p(25,14,'K');c.r(23,16,25,16,'S');c.p(22,16,'K');c.p(26,16,'K')
    c.p(19,14,'S');c.p(29,14,'S')
    if v==2:
        for (x,y) in [(24,1),(24,2),(23,3),(25,3),(24,4),(24,5),(20,4),(19,5),(28,4),(29,5),(17,7),(31,7)]: c.p(x,y,'y')
        c.p(24,3,'Y')
    if v==3:
        for (x,y) in [(26,7),(27,8),(28,9),(28,10),(29,11),(29,13),(30,14),(30,15),(31,16)]: c.p(x,y,'x')
        c.p(28,12,'B')
def beard(c,v):
    # barbe poivre et sel, pleine et taillée court : la cinquantaine
    c.row(17,19,29,'b');c.p(18,16,'b');c.p(30,16,'b');c.row(18,21,27,'B');c.p(24,18,'K')
    ell(c,24,20,8.4,4.4,'b');c.r(16,15,17,21,'b');c.r(31,15,32,21,'B');c.r(27,19,32,23,'B');c.r(18,23,30,24,'b');c.r(20,25,28,25,'b')
    for (x,y) in [(19,20),(21,22),(20,24),(23,21),(25,23)]: c.p(x,y,'W')
    for (x,y) in [(22,20),(24,22),(26,24),(18,22)]: c.p(x,y,'B')
    if v==3:
        for y in range(26,30): c.p(23,y,'b' if y%2 else 'B');c.p(25,y,'B' if y%2 else 'b')
        c.row(30,23,25,'a')
P.update({'d':'#3c4a5c','D':'#262f3c','E':'#56677c','t':'#d0a040','T':'#8a6420','i':'#7a2a20','I':'#4a1410','c':'#e8e0d0','C':'#b8aa90'})
def body(c,v):
    # carrure de guerrier sous une tenue de seigneur du Conseil
    c.r(13,24,35,43,'d');c.r(30,24,35,43,'D');c.r(13,24,15,43,'E')
    c.r(21,24,27,36,'g');c.r(25,24,27,36,'G')                                   # tunique sous le manteau ouvert
    for y in range(24,44): c.p(20,y,'t');c.p(28,y,'T')                          # galons dorés
    c.row(43,13,35,'T')
    c.row(36,21,27,'L');c.r(23,35,25,37,'t');c.p(24,36,'T')                     # ceinture
    # col de fourrure très large sur les épaules
    ell(c,24,23,15,4.2,'f');ell(c,24,22.4,13,2.6,'h');c.r(9,22,13,27,'f');c.r(35,22,39,27,'F')
    for (x,y) in [(12,24),(16,25),(31,25),(36,24),(20,23),(28,23),(10,26),(38,26)]: c.p(x,y,'h' if x<24 else 'F')
    # chaîne de charge avec le pendentif de la Montagne
    for (x,y) in [(18,26),(19,27),(20,28),(21,29),(22,30),(26,30),(27,29),(28,28),(29,27),(30,26)]: c.p(x,y,'t')
    c.r(23,30,25,33,'t');c.p(24,31,'p');c.p(23,32,'p');c.p(25,32,'p');c.p(24,30,'Y');c.row(33,23,25,'T')
    c.r(16,44,22,47,'L');c.r(26,44,32,47,'L');c.row(44,16,22,'l');c.row(44,26,32,'l')  # bottes
    if v==3:  # une épaulière de pierre, le marteau porté dans le dos
        c.r(36,0,42,6,'p');c.r(40,0,42,6,'P');c.row(0,36,41,'q');c.p(39,3,'y')
        for y in range(7,22): c.p(38,y,'l');c.p(39,y,'L')
        ell(c,36,24,5.6,3.8,'p');ell(c,35,23,3.4,1.5,'q');c.r(38,24,41,27,'P');c.p(36,25,'y')
        c.r(13,37,20,38,'i');c.r(28,37,35,38,'I')                                # écharpe de commandement
def sleeve(c,x,y0,shade,hand=True):
    # manche retroussée : avant-bras nu et puissant
    c.r(x,y0,x+6,y0+8,'D' if shade else 'd');c.r(x,y0+8,x+6,y0+9,'T' if shade else 't')
    c.r(x,y0+10,x+6,y0+14,'S' if shade else 's');ell(c,x+3,y0+11,3.4,1.6,'S' if shade else 's')
    c.p(x+2 if not shade else x+4,y0+11,'w' if not shade else 'K');c.row(y0+14,x,x+6,'K' if shade else 'S')
    if hand: c.r(x+1,y0+15,x+5,y0+17,'S' if shade else 's');c.row(y0+17,x+1,x+5,'K' if shade else 'S');c.p(x+2,y0+16,'K' if shade else 'S')
def arms(c,v):
    sleeve(c,35,25,True)
    if v==1:   # un rouleau scellé à la main : l'homme du Conseil
        sleeve(c,7,25,False)
        c.r(3,38,12,40,'c');c.r(3,38,3,40,'C');c.r(12,38,12,40,'C');c.p(8,41,'i');c.p(8,42,'I');c.p(7,41,'i')
    if v==2:   # bâton de charge sculpté, surmonté d'une pierre runique
        for y in range(5,48): c.p(5,y,'l');c.p(6,y,'L')
        for y in (14,22,30): c.p(5,y,'t');c.p(6,y,'T')
        sleeve(c,7,25,False);c.r(4,40,8,42,'s');c.row(42,4,8,'S')
        ell(c,5.5,3,3.6,3,'p');c.p(4,1,'q');c.p(5,3,'y');c.p(6,2,'y');c.p(5,4,'Y');c.p(2,6,'z');c.p(8,7,'z')
    if v==3:
        sleeve(c,7,25,False)
def build(v):
    c=C(48,48)
    body(c,v);head(c,v);beard(c,v);arms(c,v)
    c.outline()
    return c.rows()
def ours(v,detail=0):
    c=C(48,48)
    if v==1:   # à quatre pattes, tête basse, grondant ; vieux pelage grisonnant
        ell(c,29,27,17,10,'u');ell(c,33,24,12,6,'U');ell(c,20,21,9,7,'u');ell(c,19,18,6,3,'v')
        for (x0,x1) in [(13,17),(20,24),(33,37),(40,44)]:
            c.r(x0,32,x1,43,'u' if x0<30 else 'U');c.r(x0,42,x1,44,'U')
            for x in range(x0,x1+1,2): c.p(x,45,'c')
        c.r(13,32,14,41,'v')
        ell(c,11,25,7.5,6.5,'u');ell(c,9,24,5,4,'v')
        ell(c,8,19,2.2,2.2,'u');ell(c,13,18.5,2.2,2.2,'u');c.p(8,19,'v');c.p(13,18,'U')
        ell(c,5,28,5,3.4,'m');c.r(1,26,3,27,'n');c.p(2,26,'B')
        c.r(3,31,9,31,'X');c.r(4,30,8,30,'x');c.p(4,32,'c');c.p(8,32,'c');c.p(5,30,'c')   # gueule entrouverte, crocs
        c.r(9,23,10,24,'n');c.p(10,23,'y');for_=[(8,22),(9,22),(10,22),(11,23)]
        for (x,y) in for_: c.p(x,y,'U')
        for (x,y) in [(22,24),(27,22),(31,20),(36,22),(40,24),(25,30),(38,30),(17,27)]: c.p(x,y,'V')   # poils grisonnants
        for (x,y) in [(15,24),(16,29),(12,30)]: c.p(x,y,'m')
        for (x,y) in [(24,18),(25,19),(26,20)]: c.p(x,y,'X')   # vieille cicatrice
    if v==2:   # dressé, pattes levées, rugissant
        ell(c,24,31,13,14,'u');ell(c,28,32,9,12,'U');ell(c,22,31,10,12,'u');ell(c,24,33,7,9,'v')
        ell(c,24,12,9,8,'u');ell(c,27,13,6,6,'U');ell(c,23,11,7,6.5,'u')
        ell(c,16,5,2.8,2.8,'u');ell(c,32,5,2.8,2.8,'U');c.p(16,5,'n');c.p(32,5,'n')
        ell(c,24,16,5,3.8,'m');ell(c,24,17,3.4,2.6,'X');ell(c,24,17.4,2.4,1.6,'x')
        c.p(21,15,'c');c.p(27,15,'c');c.p(22,19,'c');c.p(26,19,'c')        # crocs
        c.r(23,12,25,13,'n');c.p(24,12,'B')
        c.r(19,10,20,11,'n');c.r(28,10,29,11,'n');c.p(20,10,'y');c.p(28,10,'y')
        for (x,y) in [(18,9),(19,9),(20,9),(21,10),(30,9),(29,9),(28,9),(27,10)]: c.p(x,y,'U')
        # pattes avant levées, griffes
        ell(c,8,17,4,6,'u');ell(c,40,17,4,6,'U');c.r(9,21,13,27,'u');c.r(35,21,39,27,'U')
        for (x,y) in [(5,11),(7,10),(9,10),(11,11),(37,11),(39,10),(41,10),(43,11)]: c.p(x,y,'c')
        c.r(14,42,20,46,'u');c.r(28,42,34,46,'U')
        for x in (14,16,18,20,28,30,32,34): c.p(x,47,'c')
        for (x,y) in [(18,26),(30,28),(21,36),(27,38),(16,20)]: c.p(x,y,'V')
        for (x,y) in [(29,24),(30,25),(31,26)]: c.p(x,y,'X')
    if v==1 and detail==1:   # dos hérissé de pics de roche et de cristaux d'ambre (il fait corps avec la montagne)
        spikes=[(17,18,6,'p'),(21,17,9,'P'),(25,16,8,'y'),(29,15,10,'p'),(33,16,8,'P'),(37,17,7,'y'),(41,19,5,'p')]
        for (x0,base,h,col) in spikes:
            for k in range(h):
                w=1 if k<h-2 else 0
                if k>h*0.6: w=0
                if k<2: w=2
                for x in range(x0-w,x0+w+1):
                    cc=col
                    if col=='y': cc='Y' if x<x0 else ('y' if x==x0 else 'T')
                    else: cc='q' if x<x0 else (col if x==x0 else 'P')
                    c.p(x,base-k,cc)
        c.p(10,23,'y')
    if v==1 and detail==2:   # runes druidiques luisantes dans le pelage, yeux d'ambre
        runes=[[(0,0),(0,1),(0,2),(0,3),(1,1),(2,0)],[(0,0),(1,1),(2,2),(1,3),(0,4),(2,0)],[(1,0),(0,1),(2,1),(1,2),(1,3),(1,4)],[(0,0),(0,1),(0,2),(1,2),(2,2),(2,1),(2,0)]]
        for (ox,oy,r) in [(21,19,0),(27,18,1),(33,19,2),(39,21,3),(15,35,2),(41,35,0)]:
            for (dx,dy) in runes[r]: c.p(ox+dx,oy+dy,'y')
        c.p(9,23,'y');c.p(10,23,'Y');c.p(10,24,'y')
        for (x,y) in [(8,21),(12,21),(6,23),(25,16),(36,17)]: c.p(x,y,'Y')
    if v==1 and detail==3:   # cornes de pierre recourbées et mousse sur le dos : une créature des anciens druides
        for (x,y) in [(7,17),(8,17),(6,16),(7,16),(5,15),(6,15),(4,14),(5,14),(4,13),(4,12),(5,11),(6,10),
                      (13,16),(14,16),(14,15),(15,15),(15,14),(16,14),(16,13),(17,12),(17,11),(16,10)]: c.p(x,y,'p')
        for (x,y) in [(5,13),(5,12),(16,12),(16,11)]: c.p(x,y,'q')
        for (x,y) in [(7,15),(15,13)]: c.p(x,y,'P')
        for (x,y) in [(18,15),(19,14),(20,15),(23,14),(24,13),(25,14),(28,13),(29,14),(33,15),(34,14),(38,16),(21,15),(27,14),(31,14),(22,14),(26,13),(30,13),(36,15)]: c.p(x,y,'j')
        for (x,y) in [(19,13),(24,12),(29,13),(34,13)]: c.p(x,y,'z')
        c.p(24,11,'D');c.p(29,12,'D');c.p(10,23,'y')
    c.outline()
    return c.rows()

def ours_digne(detail=0):
    # Mâchefer assis bien droit, tête haute, gueule fermée : un gardien calme et noble (v4, demande de Théo)
    c=C(48,48)
    ell(c,13,39,7,7,'u');ell(c,35,39,7,7,'U');c.r(8,44,18,46,'u');c.r(30,44,40,46,'U')   # cuisses de part et d'autre
    for x in (8,10,12,36,38,40): c.p(x,47,'c')
    ell(c,24,28,11,13,'u');ell(c,29,29,6,11,'U');ell(c,23,28,8,12,'u')      # torse dressé, large poitrail
    ell(c,24,29,6,8,'v');ell(c,24,25,7,3,'u')
    for (x,y) in [(22,27),(25,30),(23,33),(26,26),(21,31)]: c.p(x,y,'V')
    # pattes avant droites, bien détachées
    c.r(16,33,21,44,'u');c.r(16,33,17,44,'v');c.r(21,33,21,44,'U')
    c.r(27,33,32,44,'U');c.r(27,33,27,44,'n')
    c.r(15,44,22,46,'u');c.r(26,44,33,46,'U');c.p(18,45,'U');c.p(20,45,'U');c.p(29,45,'n');c.p(31,45,'n')
    for x in (15,17,19,21,27,29,31,33): c.p(x,47,'c')
    ell(c,24,12,8.6,7.6,'u');ell(c,27,13,5.6,6,'U');ell(c,23,11.6,6.8,6.6,'u')   # tête haute
    ell(c,17,5,2.6,2.6,'u');ell(c,31,5,2.6,2.6,'U');c.p(17,5,'v');c.p(31,5,'n')
    ell(c,24,16,4.2,3.2,'m');c.r(26,15,28,18,'M')
    c.r(23,13,25,14,'n');c.p(23,13,'B')
    c.row(18,22,26,'M');c.p(24,17,'M')
    c.r(19,11,21,11,'n');c.r(27,11,29,11,'n');c.row(10,19,21,'U');c.row(10,27,29,'U')
    c.p(20,11,'y' if detail==2 else 'w');c.p(28,11,'y' if detail==2 else 'w')
    for (x,y) in [(28,7),(29,8),(29,9)]: c.p(x,y,'X')
    for (x,y) in [(20,7),(22,6),(18,13),(30,14)]: c.p(x,y,'V')
    if detail==1:   # crête de roche et d'ambre sur le crâne et les épaules
        for (x0,base,h,col) in [(21,5,4,'p'),(24,4,6,'y'),(27,5,4,'P'),(14,20,4,'p'),(34,20,4,'P'),(12,23,3,'y'),(36,23,3,'y')]:
            for k in range(h):
                w=1 if k<h-2 else 0
                for x in range(x0-w,x0+w+1):
                    if col=='y': cc='Y' if x<x0 else ('y' if x==x0 else 'T')
                    else: cc='q' if x<x0 else (col if x==x0 else 'P')
                    c.p(x,base-k,cc)
    if detail==2:
        for (x,y) in [(24,24),(24,25),(24,26),(24,27),(23,25),(25,25),(22,28),(26,28),(23,29),(25,29),(24,30),
                      (18,36),(18,37),(18,38),(19,37),(29,36),(29,37),(29,38),(30,37),(24,3),(23,4),(25,4)]: c.p(x,y,'y')
        c.p(24,25,'Y');c.p(24,29,'Y')
    if detail==3:
        for (x,y) in [(18,4),(17,3),(16,2),(15,2),(14,3),(13,4),(13,5),(30,4),(31,3),(32,2),(33,2),(34,3),(35,4),(35,5)]: c.p(x,y,'p')
        for (x,y) in [(16,1),(15,1),(32,1),(33,1)]: c.p(x,y,'q')
        for (x,y) in [(14,20),(15,19),(16,19),(17,18),(31,18),(32,19),(33,19),(34,20),(13,21),(35,21)]: c.p(x,y,'j')
        for (x,y) in [(15,18),(16,18),(32,18),(33,18)]: c.p(x,y,'z')
        c.p(34,18,'D')
    c.outline()
    return c.rows()
