import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
f,ax=plt.subplots(figsize=(11,6.5),dpi=110)
def R(xa,xb,ya,yb,**k): ax.add_patch(Polygon([(xa,ya),(xb,ya),(xb,yb),(xa,yb)],closed=True,**k))
# tray seen from above when open; x = ky (lunghezza), y = kx (larghezza; cerniera in basso)
x0,x1=-56.9,132.4; R(x0,x1,-10.4,95.4,fc='silver',ec='k'); R(-53.5,129,-7,92,fc='#eee',ec='k')
R(-53.5,129,-7,-5.8,fc='#c0392b',alpha=.7); R(-53.5,-52.3,-7,92,fc='#c0392b',alpha=.7)
R(-53.5,111.5,-7,83,fc='white',ec='k',hatch='..'); ax.text(29,38,'breadboard doppia 165 × 90',ha='center',fontsize=10)
for kx in (12,68): R(113.5,129,kx-7,kx+7,fc='#aaa',ec='k')
R(113,125,-6,81,fc='gold',ec='k',alpha=.85); R(110,113,-6,81,fc='goldenrod',ec='k',alpha=.85)
for kx in (12,68):
    ax.add_patch(plt.Circle((119,kx),6,fc='darkgoldenrod',ec='k')); R(115,123,kx-1.7,kx+1.7,fc='white',ec='k',lw=.5)
ax.annotate('',xy=(112,40),xytext=(124,40),arrowprops=dict(arrowstyle='->',color='r',lw=2))
ax.text(-20,-13,'lato cerniera: dentino 1,2 mm',fontsize=8,color='#c0392b')
ax.text(-62,40,'bordo corto lato batteria:\ndentino 1,2 mm',fontsize=8,color='#c0392b',ha='right',va='center')
ax.text(119,-13,'barra con dentino 3 mm,\n2 pomelli M3 su inserti',fontsize=8,ha='center',va='top')
ax.set_xlim(-100,140); ax.set_ylim(-22,100); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Vassoio aperto visto dall\'alto: breadboard doppia bloccata su tre lati',fontsize=10)
plt.tight_layout(); plt.savefig('v2_vassoio_doppia.png')
