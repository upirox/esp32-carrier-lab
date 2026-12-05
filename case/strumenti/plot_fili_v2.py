import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
x0,x1,y0,y1,bw0,bw1,wall=-8,93,-54.5,130,-5.5,-7.5,2.4
kA,kB=17,91; cy=[-41.5,-20.5]
f,ax=plt.subplots(figsize=(12,8.5),dpi=110)
T=lambda kx,ky:(-ky,-kx)
def R(a,b,c,d,**k): ax.add_patch(Polygon([T(a,c),T(b,c),T(b,d),T(a,d)],closed=True,**k))
def C(x,y,r,**k): ax.add_patch(Circle(T(x,y),r,**k))
def L(pts,**k): ax.plot(*zip(*[T(*p) for p in pts]),**k)
R(x0-wall,x1+wall,y0-wall,y1+wall,fc='#ddd',ec='k'); R(x0,x1,y0,y1,fc='white',ec='k')
R(x0,x1,bw1,bw0,fc='k'); R(13,15,y0,bw1,fc='k')
R(14,17.8,y0,bw1,fc='#888'); R(90.2,93,y0,bw1,fc='#888')
for sx in (32,54,72): R(sx-1.2,sx+1.2,y0,bw1,fc='#bbb',ec='#888')
for c in cy:
    R(19.3,84.3,c-9.2,c+9.2,fc='#f99',ec='r',alpha=.8); ax.text(*T(52,c),'18650',ha='center',va='center',fontsize=8,rotation=90)
    R(16.2,17,c-5.4,c+5.4,fc='#555'); R(91,91.8,c-5.4,c+5.4,fc='#555')
    ax.text(*T(22,c+7.5),'−',fontsize=12,ha='center',va='center'); ax.text(*T(86,c+7.5),'+',fontsize=12,ha='center',va='center')
R(0,92,0,122.5,fc='#cfe8cf',ec='g',alpha=.5)
cov=[(x0+.3,y0+.3),(12.7,y0+.3),(12.7,-5.2),(80,-5.2),(80,30.6),(x0+.3,30.6)]
ax.add_patch(Polygon([T(*p) for p in cov],closed=True,fc='orange',alpha=.25,ec='darkorange',lw=1.5,ls='--'))
ax.text(*T(40,14),'copertura 230 V',ha='center',va='center',fontsize=8,color='saddlebrown')
R(x0+.3,41,29.4,30.6,fc='darkorange',alpha=.8)
R(0,12,y0,y0+14,fc='#333'); ax.text(*T(6,y0+7),'C8',color='w',ha='center',va='center',fontsize=7,rotation=90)
R(3,39,39,62,fc='orange',alpha=.45); ax.text(*T(21,50),'PowerBoost',ha='center',va='center',fontsize=8)
R(3,7,42,48,fc='white',ec='k'); ax.text(*T(10,45),'JST',ha='center',va='center',fontsize=7)
R(1.5,53.3,81.3,106.7,fc='#99f',alpha=.4); ax.text(*T(27,94),'DevKit',ha='center',va='center',fontsize=8)
R(77,83,bw1,bw0,fc='lime',ec='g')
for ky in (8,28):
    for dx in (-3,3): C(80+dx,ky,1,fc='b')
for kx in (8,25,45,62):
    for dy in (-3,3): C(kx,34+dy,1,fc='b')
o=0.5
L([(15.5,cy[0]),(15.5,-9.3)],color='k',lw=2.5); L([(15.5,cy[1]),(15.5,-9.3)],color='k',lw=2.5)
L([(15.5,-9.3),(78.5,-9.3),(78.5,-3),(79.3,-3),(79.3,34-o),(-4,34-o),(-4,44),(5,44)],color='k',lw=2.5,label='− batteria')
L([(92.3,cy[0]),(92.3,-8.6)],color='r',lw=2.5); L([(92.3,cy[1]),(92.3,-8.6)],color='r',lw=2.5)
L([(92.3,-8.6),(81.5,-8.6),(81.5,-3),(80.7,-3),(80.7,34+o),(-4.8,34+o),(-4.8,46),(5,46)],color='r',lw=2.5,label='+ batteria')
ax.annotate('1: i fili escono dalle fessure,\npassano sopra la testata\ne scendono nel canale sul fondo',xy=T(15.5,-25),xytext=T(-2,-62),fontsize=7,arrowprops=dict(arrowstyle='->'))
ax.annotate('2: passaggio basso\nnella parete del vano',xy=T(80,-6.5),xytext=T(108,-25),fontsize=7,arrowprops=dict(arrowstyle='->'))
ax.annotate('3: sotto la PCB, tra i pioli',xy=T(80,18),xytext=T(108,30),fontsize=7,arrowprops=dict(arrowstyle='->'))
ax.annotate('4: oltre il bordino della copertura,\nrisale nel vano lato antenna',xy=T(-4.4,40),xytext=T(62,64),fontsize=7,arrowprops=dict(arrowstyle='->'))
ax.set_aspect('equal'); ax.autoscale(); ax.margins(0.04); ax.axis('off'); ax.legend(loc='lower left',fontsize=8)
ax.set_title('Scatola v2: fili dalle batterie al PowerBoost\n(vano a destra, ESP a sinistra, antenna in alto)',fontsize=10,pad=18)
plt.tight_layout(); plt.savefig('v2_fili_batteria.png')
