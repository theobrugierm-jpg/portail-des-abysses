class C:
    def __init__(s,w,h): s.w,s.h=w,h; s.g=[['.']*w for _ in range(h)]
    def p(s,x,y,c):
        if 0<=x<s.w and 0<=y<s.h: s.g[y][x]=c
    def r(s,x0,y0,x1,y1,c):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): s.p(x,y,c)
    def row(s,y,x0,x1,c): s.r(x0,y,x1,y,c)
    def outline(s):
        add=[]
        for y in range(s.h):
            for x in range(s.w):
                if s.g[y][x]=='.':
                    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                        X,Y=x+dx,y+dy
                        if 0<=X<s.w and 0<=Y<s.h and s.g[Y][X] not in '.o': add.append((x,y));break
        for x,y in add: s.g[y][x]='o'
    def rows(s): return [''.join(r) for r in s.g]
def ell(c,cx,cy,rx,ry,col):
    for y in range(c.h):
        for x in range(c.w):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: c.p(x,y,col)
