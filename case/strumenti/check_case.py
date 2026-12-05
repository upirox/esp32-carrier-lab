import os, sys
GEN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'pcb', 'generatori')
import sys, math
sys.argv=['x',os.path.join(GEN, 'generato', 'esp32c6-lab-carrier.kicad_pcb'),'/dev/null']
sys.path.insert(0, GEN)
src=open(os.path.join(GEN, 'render.py')).read().split('# ---------------- checks')[0]
exec(src)
bbox = {r: (min(x for x, y in v), min(y for x, y in v), max(x for x, y in v), max(y for x, y in v)) for r, v in crt.items()}
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
gap_l,gap_r,gap_bot,wall=8,1,7.5,2.4; gap_top=23.5+2+0.5
x0,x1,y0,y1=-gap_l,92+gap_r,-gap_top,122.5+gap_bot
fig,ax=plt.subplots(figsize=(8,11),dpi=110)
R=lambda xa,xb,ya,yb,**k: ax.add_patch(Rectangle((xa,ya),xb-xa,yb-ya,**k))
R(x0-wall,x1+wall,y0-wall,y1+wall,fc='#ddd',ec='k'); R(x0,x1,y0,y1,fc='white',ec='k')
R(0,92,0,122.5,fc='#cfe8cf',ec='g')
for ref,v in bbox.items(): R(v[0],v[2],v[1],v[3],fc='none',ec='#888',lw=0.5); ax.text((v[0]+v[2])/2,(v[1]+v[3])/2,ref,fontsize=5,ha='center')
R(x0,x1,-2.5,-0.5,fc='k')  # bay wall
R(15.5,92.5,-24,-3,fc='#f99',ec='r'); ax.text(54,-13,'18650',ha='center')
R(13,15,-26,-0.5,fc='k'); R(0,12,-26,-10,fc='#333',alpha=.6); ax.text(6,-18,'C8',color='w',ha='center')
R(-2.5,13.5,-28.4,-26,fc='r'); R(-7,-1,-2.5,-0.5,fc='lime')
for ky in (-15,18.5,52,85.5,119,-8,45.5,25.5,79,59,112.5):
    R(95.4,98.4,ky-2,ky+2,fc='none',ec='k'); R(-13.4,-10.4,ky-2,ky+2,fc='none',ec='k')
R(95.4,98.4,-28.4,132.4,fc='#bbb',alpha=.4); R(-13.4,-10.4,-28.4,132.4,fc='#bbb',alpha=.4)
for p in [(x0+3.5,y0+3.5),(x1-3.5,y0+3.5),(x0+3.5,y1-3.5),(x1-3.5,y1-3.5)]: ax.add_patch(Circle(p,3.5,fc='b'))
for h in [(4,4),(88,4),(4,118.5),(88,118.5)]: ax.add_patch(Circle(h,3.5,fc='c'))
R(0,90,68,120.5,fc='none',ec='orange',lw=1.5); R(-1.5,91.5,66.5,122,fc='none',ec='orange',ls='--')
for t in [(30,64.5),(60,64.5),(30,124.5),(60,124.5)]: ax.add_patch(Circle(t,3,fc='orange'))
R(8,58,76.5,80.5,fc='y'); R(8,58,109,113,fc='y')
for x in range(42,75,4): R(x,x+1.6,6,24,fc='purple')
R(-6.4,1.5,83.2,104.8,fc='#99f',alpha=.5)
# wall openings marks
R(x1,x1+wall,39.5,64,fc='r'); R(x1,x1+wall,76,98.5,fc='r'); R(x1,x1+wall,71.3-3.5,71.3+3.5,fc='m')
R(6,63,y1,y1+wall,fc='r'); 
for x in (70,85): R(x-6.25,x+6.25,y1,y1+wall,fc='pink')
R(66,80,-2.5,-0.5,fc='lime')
R(-10.4,95.4,132.4,135.4,fc='#bbb',alpha=.4)
for kx in (9,76,15.75,69.25): R(kx-2,kx+2,132.4,135.4,fc='none',ec='k')
ax.set_xlim(-16,102); ax.set_ylim(138,-32); ax.set_aspect('equal'); plt.tight_layout(); plt.savefig('top.png')
