import math
r=3.5; off=4.0; rim=3.4; rim_h=11; lid_t=3; top=off+r*math.sqrt(2); H=38
def in_poly(P,x,z):
    c=False;n=len(P)
    for i in range(n):
        x1,z1=P[i];x2,z2=P[(i+1)%n]
        if (z1>z)!=(z2>z) and x<(x2-x1)*(z-z1)/(z2-z1)+x1: c=not c
    return c
def hull(P):
    P=sorted(set(P))
    cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];up=[]
    for p in P:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]
circ=[(r*math.cos(2*math.pi*t/96),r*math.sin(2*math.pi*t/96)) for t in range(96)]
tear=hull(circ+[(off,0),(off+rim,0),(off+rim,top),(off,top)])
ledge=[(-4,-4),(4.5,-4),(4.5,-18.5),(-4,-10)]
# lid samples (rx,rz) closed: rim+plate near hinge + knuckle variants
def lid_pts(seg):
    pts=[]
    for i in range(0,int((off+40)*10)+1,2):
        x=i/10
        for j in range(0,int((rim_h+lid_t)*10)+1,2):
            z=j/10
            if off<=x<=off+rim and z<=rim_h: pts.append((x,z))
            elif off<=x and rim_h<=z<=rim_h+lid_t: pts.append((x,z))
    if seg=='lid':
        for i in range(-40,80,2):
            for j in range(-40,100,2):
                x,z=i/10,j/10
                if x*x+z*z<=r*r or (z>=0 and in_poly(tear,x,z)): pts.append((x,z))
    return pts
def base_hit(seg,ver,x,z):
    if 4<=x<=6.4 and z<=0: return True          # parete
    if seg=='base':
        if x*x+z*z<=r*r or (-3<=x<=4.5 and -4.5<=z<=0) or in_poly(ledge,x,z): return True
    if seg=='lid' and ver=='old' and in_poly(ledge,x,z): return True   # battuta continua (base vecchia)
    return False
for ver in ('old','new'):
    for seg in ('lid','base'):
        P=lid_pts(seg); first=None
        for d in range(1,181):
            t=math.radians(d); c,s=math.cos(t),math.sin(t)
            if any(base_hit(seg,ver,x*c-z*s,x*s+z*c) for x,z in P):
                first=d; break
        print(ver,'segmento',seg,'primo contatto a',first,'gradi')
