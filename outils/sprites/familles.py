from eng import C,ell
import slime as SL
def shade(c,cx,cy,rx,ry,box=None,deep=False):
    for y in range(c.h):
        for x in range(c.w):
            if c.g[y][x]!='q': continue
            if box and not (box[0]<=x<=box[2] and box[1]<=y<=box[3]): continue
            sc=((x-cx)/rx)*0.55+((y-cy)/ry)*0.85
            if sc>0.62: c.p(x,y,'V')
            elif sc>0.40: c.p(x,y,'k')
            elif sc<-0.55: c.p(x,y,'h')
def eye(c,x,y,h=3):
    c.r(x,y,x+1,y+h-1,'e');c.p(x,y,'w')
def oiseau(e):
    c=C(32,32)
    # queue
    for i in range(5): c.r(23+i,16+i//2,24+i,18+i//2,'q')
    c.r(26,15,29,16,'z');c.p(30,14,'z')
    ell(c,15,18,9,8,'q')                 # corps rond
    ell(c,11,13,6.5,6,'q')               # tête
    shade(c,13,16,10,9)
    ell(c,15,22,5,3.5,'h')               # ventre clair
    # aile
    ell(c,19,18,5,4,'k');c.r(17,21,23,22,'V');c.p(22,15,'h');c.p(20,15,'h')
    # aigrette
    c.r(10,5,11,7,'z');c.r(13,4,14,7,'z');c.p(12,6,'z');c.p(9,6,'z')
    eye(c,8,11);c.p(6,14,'m')
    c.r(2,13,5,14,'M');c.r(3,15,5,15,'G');c.p(1,13,'M')  # bec
    c.r(12,26,12,28,'G');c.r(17,26,17,28,'G');c.row(28,10,13,'G');c.row(28,16,19,'G')
    c.p(7,8,'w') if False else None
    c.outline();return c.rows()
def bete(e):
    c=C(32,32)
    # queue
    for i in range(6): c.p(26+i//2,13+i,'q');c.p(27+i//2,13+i,'q')
    c.r(28,10,30,13,'z');c.p(29,9,'z')
    ell(c,18,19,9,5.5,'q')               # corps
    ell(c,9,14,6.5,5.5,'q')              # tête
    c.r(4,10,6,8,'q');c.r(5,6,7,9,'q');c.r(11,6,13,9,'q');c.p(6,5,'q');c.p(12,5,'q')  # oreilles
    for x in (11,15,21,25): c.r(x,23,x+2,28,'q')   # pattes
    shade(c,15,16,12,9)
    c.p(6,7,'z');c.p(12,7,'z')
    # crinière d'élément
    for (x,y) in [(13,10),(14,9),(15,11),(16,12),(14,12),(12,11),(15,14)]: c.p(x,y,'z')
    ell(c,5,16,3,2.2,'h');c.p(2,15,'e');c.p(3,15,'e')
    eye(c,7,12);c.p(9,15,'m')
    c.row(17,4,6,'e') if False else None
    for x in (11,15,21,25): c.row(28,x,x+2,'V')
    c.outline();return c.rows()
def golem(e):
    c=C(32,32)
    c.r(9,25,13,29,'q');c.r(18,25,22,29,'q')          # jambes
    ell(c,15.5,17,9,8,'q')                             # torse
    ell(c,15.5,7,5,4.5,'q')                            # tête
    ell(c,4.5,18,3.5,6,'q');ell(c,26.5,18,3.5,6,'q')   # bras
    c.r(2,22,7,26,'q');c.r(24,22,29,26,'q')            # poings
    shade(c,15,15,14,13)
    # fissures + plaques
    for (x,y) in [(11,14),(12,15),(12,16),(20,13),(21,14),(19,20),(10,21),(5,16),(26,15)]: c.p(x,y,'V')
    c.row(10,11,20,'V')
    for y in range(12,26):
        for x in (8,23):
            if c.g[y][x]!='.': c.p(x,y,'o')
    for x in range(12,20):
        if c.g[11][x]!='.': c.p(x,11,'V')
    # cœur lumineux
    ell(c,15.5,17,2.6,2.6,'z');c.p(15,16,'w')
    # yeux brillants
    c.r(13,6,14,7,'z');c.r(17,6,18,7,'z')
    # cailloux sur les épaules
    c.r(7,10,9,11,'h');c.r(22,10,24,11,'h')
    c.outline();return c.rows()
def dragon(e):
    c=C(32,32)
    # ailes
    for i in range(8):
        c.r(1+i,6+i//2,3+i,12+i//2,'k');c.r(29-i,6+i//2,31-i-1,12+i//2,'k')
    c.p(1,5,'k');c.p(30,5,'k')
    ell(c,15.5,21,7.5,7,'q')                # corps
    ell(c,15.5,11,7,6,'q')                  # tête
    c.r(10,26,13,29,'q');c.r(18,26,21,29,'q')
    # queue
    for i in range(6): c.r(21+i,25-i//2,22+i,26-i//2,'q')
    c.p(28,22,'z');c.p(29,21,'z');c.p(28,21,'z')
    shade(c,15,15,10,12)
    ell(c,15.5,22,4,5,'h')                  # ventre
    for y in (20,22,24): c.row(y,13,18,'k')
    # cornes
    c.r(10,3,11,5,'z');c.r(20,3,21,5,'z');c.p(9,2,'z');c.p(22,2,'z')
    # crête
    c.p(15,4,'z');c.p(16,4,'z');c.p(15,5,'z')
    eye(c,11,10);eye(c,18,10)
    c.p(13,14,'V');c.p(18,14,'V');c.p(9,13,'m');c.p(22,13,'m')
    c.r(14,15,17,15,'e')
    c.outline();return c.rows()
def esprit(e):
    c=C(32,32)
    ell(c,15.5,13,9,9,'q')                  # capuche / tête
    # traîne ondulante
    for y in range(18,30):
        w=8-(y-18)//2
        off=[0,1,1,0,-1,-1][(y//2)%6]
        c.r(int(15.5-w)+off,y,int(15.5+w)+off,y,'q')
    shade(c,15,16,10,13)
    # visage masque
    ell(c,15.5,14,5.5,5,'e')
    c.r(12,13,13,15,'z');c.r(18,13,19,15,'z');c.p(12,13,'w');c.p(18,13,'w')
    # orbes autour
    for (x,y) in [(3,9),(28,8),(4,22),(27,23)]:
        c.r(x,y,x+1,y+1,'z');c.p(x,y,'w')
    # couronne / diadème
    c.r(13,3,18,3,'z');c.p(12,2,'z');c.p(15,1,'z');c.p(16,1,'z');c.p(19,2,'z')
    c.outline();return c.rows()
FAM=[lambda e:SL.slime(32,e),oiseau,bete,golem,dragon,esprit]
def build(r,e): return FAM[r](e)
