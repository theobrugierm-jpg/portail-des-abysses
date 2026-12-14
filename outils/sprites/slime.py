from eng import C,ell
# q=base v=clair V=ombre z=accent (couleurs remplacées par élément à l'affichage)
def slime(N,el):
    c=C(N,N); s=N/32
    cx=N/2-0.5; cy=N*0.64; rx=N*0.40; ry=N*0.30
    ell(c,cx,cy,rx,ry,'q')
    # pointe de goutte
    tip=int(cy-ry-N*0.10)
    for y in range(tip,int(cy)):
        hw=max(0,(y-tip)*0.55*(1 if N>16 else 0.8))
        for x in range(int(cx-hw+0.5),int(cx+hw+0.5)+1): c.p(x,y,'q')
    # base aplatie
    by=int(cy+ry*0.75)
    for y in range(by,int(cy+ry)+1):
        for x in range(int(cx-rx*0.95),int(cx+rx*0.95)+1):
            if c.g[y][x]=='q' or (y==by and abs(x-cx)<rx*0.85): c.p(x,y,'q')
    # ombrage par bandes (lumière en haut à gauche)
    for y in range(c.h):
        for x in range(c.w):
            if c.g[y][x]!='q': continue
            sc=((x-cx)/rx)*0.55+((y-cy)/ry)*0.85
            if sc>0.62: c.p(x,y,'V')
            elif sc>0.30 and N>=48: c.p(x,y,'k')
            elif sc>0.42 and N>=24: c.p(x,y,'k') if N>=32 else c.p(x,y,'V')
            elif sc<-0.55 and N>=32: c.p(x,y,'h')
    # reflet
    ell(c,cx-rx*0.45,cy-ry*0.35,max(1,rx*0.18),max(1,ry*0.28),'v')
    c.p(int(cx-rx*0.5),int(cy-ry*0.55),'w')
    if N>=32: c.p(int(cx-rx*0.38),int(cy-ry*0.62),'w');c.p(int(cx-rx*0.62),int(cy-ry*0.2),'v')
    # yeux
    ex=[int(cx-rx*0.32)-(1 if N>=48 else 0),int(cx+rx*0.22)]; ey=int(cy-ry*0.05)
    ew,eh={16:(1,2),24:(2,2),32:(2,3),48:(4,5)}[N]
    for x0 in ex:
        c.r(x0,ey,x0+ew-1,ey+eh-1,'e')
        if N>=24: c.p(x0,ey,'w')
        if N>=48: c.p(x0+1,ey,'w');c.p(x0,ey+1,'w');c.p(x0+2,ey+3,'w')
    # bouche + joues
    my=ey+eh+(0 if N<24 else 1); mx=int(cx-0.5)
    if N>=32: c.p(mx-1,my,'e');c.p(mx,my+1,'e');c.p(mx+1,my+1,'e');c.p(mx+2,my,'e')
    elif N>=24: c.r(mx,my,mx+1,my,'e')
    if N>=24: c.r(ex[0]-ew-(1 if N>=32 else 0),my-1,ex[0]-1,my-1,'m');c.r(ex[1]+ew,my-1,ex[1]+ew+ew-1+(1 if N>=32 else 0),my-1,'m')
    # bulles internes (48)
    if N>=48:
        for (x,y) in [(cx+rx*0.45,cy+ry*0.2),(cx+rx*0.25,cy+ry*0.5),(cx-rx*0.1,cy+ry*0.6)]:
            c.p(int(x),int(y),'v');c.p(int(x)+1,int(y),'v')
        # goutte qui coule
        dx=int(cx+rx*0.6);dy=int(cy+ry*0.9);c.r(dx,dy,dx+1,dy+3,'q');c.p(dx,dy+3,'v')
    # décor d'élément
    t=tip
    if N>=24:
        k=max(1,round(s*2))
        if el==0:   # flamme au sommet
            for i,(dx,dy,col) in enumerate([(0,-1,'z'),(0,-2,'z'),(-1,-2,'v'),(1,-3,'z'),(0,-3,'v'),(0,-4,'z'),(-1,-5,'z'),(1,-6,'z')]):
                if N>=32 or i<5: c.p(int(cx)+dx,t+dy,col)
            if N>=48: c.p(int(cx)+2,t-4,'z');c.p(int(cx)-2,t-3,'v');c.p(int(cx)+1,t-8,'z')
        if el==1:   # mèche en vague
            for (dx,dy) in [(0,-1),(1,-2),(2,-2),(3,-1)][: (4 if N>=32 else 3)]: c.p(int(cx)+dx,t+dy,'q')
            c.p(int(cx)+2,t-3,'z') if N>=32 else None
        if el==2:   # pousse de feuilles
            c.p(int(cx),t-1,'z');c.p(int(cx),t-2,'z');c.p(int(cx)-1,t-3,'z');c.p(int(cx)+1,t-3,'z')
            if N>=32: c.p(int(cx)-2,t-3,'z');c.p(int(cx)+2,t-4,'z');c.p(int(cx)+1,t-4,'z')
            if N>=48: c.p(int(cx)-3,t-4,'z');c.p(int(cx)+3,t-5,'z')
        if el==3:   # antenne éclair
            for (dx,dy) in [(0,-1),(1,-2),(0,-3),(1,-4),(2,-5)][:(5 if N>=32 else 3)]: c.p(int(cx)+dx,t+dy,'z')
        if el==4:   # auréole
            hy=t-3 if N<32 else t-4; hw=int(rx*0.45)
            c.r(int(cx)-hw,hy,int(cx)+hw,hy,'z')
            if N>=32: c.p(int(cx)-hw-1,hy+1,'z');c.p(int(cx)+hw+1,hy+1,'z')
        if el==5:   # petites cornes
            for sx in (-1,1):
                bx=int(cx+sx*rx*0.5); by2=int(cy-ry*0.85)
                c.p(bx,by2,'z');c.p(bx+sx,by2-1,'z')
                if N>=32: c.p(bx+sx,by2-2,'z');c.p(bx,by2-1,'z')
    c.outline()
    return c.rows()
