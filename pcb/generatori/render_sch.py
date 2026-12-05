import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sx import parse, find, findall
s=parse(open(sys.argv[1]).read())
libs={str(x[1]):x for x in find(s,'lib_symbols')[1:]}
fig,ax=plt.subplots(figsize=(42/2.2,29.7/2.2),dpi=110)
pinpts={}
for sym in findall(s,'symbol'):
    lid=str(find(sym,'lib_id')[1]); at=find(sym,'at'); X,Y=float(at[1]),float(at[2])
    L=libs[lid]
    for u in findall(L,'symbol'):
        for r in findall(u,'rectangle'):
            a=find(r,'start');b=find(r,'end')
            x1,y1,x2,y2=X+float(a[1]),Y-float(a[2]),X+float(b[1]),Y-float(b[2])
            ax.plot([x1,x2,x2,x1,x1],[y1,y1,y2,y2,y1],'k-',lw=0.6)
        for p in findall(u,'pin'):
            pa=find(p,'at'); px,py,ang=float(pa[1]),float(pa[2]),float(pa[3]); ln=float(find(p,'length')[1])
            import math
            ex,ey=px+ln*math.cos(math.radians(ang)),py+ln*math.sin(math.radians(ang))
            ax.plot([X+px,X+ex],[Y-py,Y-ey],'r-',lw=0.6)
            nm=str(find(p,'name')[1])
            if nm not in('~',) and not nm.startswith('Pin_'):
                ax.text(X+ex+(0.6 if ang==0 else -0.6),Y-ey,nm,fontsize=3.5,ha='left' if ang==0 else 'right',va='center')
            pinpts[(round(X+px,2),round(Y-py,2))]=1
    for pr in findall(sym,'property'):
        if 'hide' in find(pr,'effects'): continue
        a=find(pr,'at'); ax.text(float(a[1]),float(a[2]),str(pr[2]),fontsize=4,color='navy',va='center')
bad=0
for l in findall(s,'label'):
    a=find(l,'at'); x,y,ang=float(a[1]),float(a[2]),float(a[3])
    if (round(x,2),round(y,2)) not in pinpts: bad+=1
    ax.text(x,y,str(l[1]),fontsize=3.5,color='green',rotation=ang if ang in(90,) else (270 if ang==270 else 0),
            ha={0:'left',180:'right'}.get(ang,'left' if ang==90 else 'right') if ang in (0,180) else 'center',
            va='bottom' if ang in (0,180) else ('bottom' if ang==90 else 'top'))
for t in findall(s,'text'):
    a=find(t,'at'); ax.text(float(a[1]),float(a[2]),str(t[1]),fontsize=5,color='purple')
for n in findall(s,'no_connect'):
    a=find(n,'at'); ax.plot(float(a[1]),float(a[2]),'bx',ms=3)
print('labels not on pin:',bad)
ax.set_xlim(0,420);ax.set_ylim(297,0);ax.set_aspect('equal');ax.axis('off')
plt.tight_layout();plt.savefig(sys.argv[2])
