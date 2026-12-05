import os, sys
GEN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'pcb', 'generatori')
import sys
sys.argv=['x',os.path.join(GEN, 'generato', 'esp32c6-lab-carrier.kicad_pcb'),'/dev/null']
sys.path.insert(0, GEN)
exec(open(os.path.join(GEN, 'render.py')).read().split('# ---------------- checks')[0])
bbox={r:(min(x for x,y in v),min(y for x,y in v),max(x for x,y in v),max(y for x,y in v)) for r,v in crt.items()}
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon as MP
gap_l,gap_r,gap_bot,wall=8,1,7.5,2.4; gap_top=26
x0,x1,y0,y1=-gap_l,92+gap_r,-gap_top,122.5+gap_bot
floor,pcbz=2.4,8.4; top=10.0; H=top+32; lid=3
fig,(ax,bx)=plt.subplots(1,2,figsize=(17,11),dpi=120,gridspec_kw={'width_ratios':[1.05,1]})
def R(a,xa,xb,ya,yb,**k): a.add_patch(Rectangle((xa,ya),xb-xa,yb-ya,**k))
# ---------- TOP VIEW ----------
R(ax,x0-wall-3,x1+wall+3,y0-wall,y1+wall+3,fc='#e8e8e8',ec='none')
R(ax,x0-wall,x1+wall,y0-wall,y1+wall,fc='#cfcfcf',ec='k'); R(ax,89.5-4,89.5+4,y0-wall-7.3,y0-wall,fc='#cfcfcf',ec='k')
R(ax,x0,x1,y0,y1,fc='white',ec='k')
R(ax,x0,x1,-2.5,-0.5,fc='#555'); R(ax,13,15,y0,-0.5,fc='#555')
R(ax,0,92,0,122.5,fc='#1d5a32',ec='#0a3',alpha=.9)
for ly,a,b in lines:
    if ly=='F.SilkS': ax.plot([a[0],b[0]],[a[1],b[1]],color='#e8e8e8',lw=.35)
for p in pads:
    if p['kind']!='np_thru_hole':
        ax.add_patch(MP(p['poly'],fc='#e05050' if p['net'] in MAINS else '#d4af37',ec='none'))
for pg in polys: ax.add_patch(MP(pg,fc='#e8e8e8',ec='none'))
# big parts
R(ax,33.4,79.1,2,27.7,fc='#444',alpha=.85); ax.text(56,15,'IRM-10-5',color='w',ha='center',fontsize=9)
R(ax,1.5,53.3,81.3,106.7,fc='#2a6fb0',alpha=.55); ax.text(27,94,'ESP32-C6 DevKit',color='w',ha='center',fontsize=9)
R(ax,-6.4,1.5,83.2,104.8,fc='#2a6fb0',alpha=.35); ax.text(-3,94,'ant.',fontsize=6,rotation=90,va='center')
R(ax,3,39.07,39,61.86,fc='#222',alpha=.55); ax.text(21,50,'PowerBoost',color='w',ha='center',fontsize=8)
R(ax,15.5,92.5,-24,-3,fc='#2f6fb6',ec='#123'); ax.text(54,-13.5,'18650 (portabatterie)',color='w',ha='center',fontsize=9)
R(ax,0,12,y0,y0+16,fc='#111'); ax.text(6,-18,'C8',color='w',ha='center',fontsize=9)
R(ax,-2.5,13.5,y0-wall-2.3,y0-wall,fc='#111')
for p in [(x0+3.5,y0+3.5),(89.5,y0-wall-3.8),(x0+3.5,y1-3.5),(x1-3.5,y1-3.5)]: ax.add_patch(Circle(p,3.5,fc='#888',ec='k'))
# hatch outline
R(ax,0,90,68,120.5,fc='none',ec='orange',lw=1.5,ls='--'); ax.text(88,119,'sportello',color='orange',ha='right',fontsize=8)
# wires
def W(a,pts,c,lw=2.6,ls='-',lab=None):
    xs,ys=zip(*pts); a.plot(xs,ys,color=c,lw=lw,ls=ls,solid_capstyle='round',label=lab,zorder=9)
W(ax,[(3.5,-5),(3.5,-3),(-3.5,-3),(-3.5,15),(1.2,15)],'#8b4513',lab='230 V (presa C8 → J1)')
W(ax,[(7.5,-5),(7.5,-2.2),(-5.5,-2.2),(-5.5,20.1),(1.2,20.1)],'#1f5fd0')
W(ax,[(90,-14),(90,-6),(73,-6),(73,-1.5),(84,6),(86,33),(5,34.5),(2,47)],'#e0201a',lab='batteria 18650 → PowerBoost (JST)')
W(ax,[(90.5,-12),(91,-5),(74.5,-4.5),(74.5,-1.5),(85,6),(87.5,34.2),(5,36),(1,48)],'#111',lw=2.2)
W(ax,[(86,96.5),(99,96.5)],'#e0201a',lw=2,lab='uscite J3 5V/3V3 (parete destra)'); W(ax,[(86,91.4),(99,91.4)],'#111',lw=2)
W(ax,[(86,62),(99,62)],'#ff9900',lw=2,lab='UPS esterno J5 (opz.)')
for x in (10,13.5,17,20.5): W(ax,[(x,117.5),(x,138)],'#7a3fb0',lw=1.5)
ax.plot([],[],color='#7a3fb0',lw=1.5,label='GPIO J9 → breadboard / sensori')
# exits
R(ax,x1,x1+wall,39.5,64,fc='#f66'); R(ax,x1,x1+wall,76,98.5,fc='#f66'); R(ax,x1,x1+wall,67.8,74.8,fc='m')
R(ax,6,63,y1,y1+wall,fc='#f66'); R(ax,x1+wall,x1+wall+3,y0-wall,y1+wall,fc='#999'); R(ax,x0-wall-3,x0-wall,y0-wall,y1+wall,fc='#999'); R(ax,x0-wall,x1+wall,y1+wall,y1+wall+3,fc='#999')
ax.annotate('interruttore\n5V',(x1+wall,71.3),(103,71.3),fontsize=8,va='center',arrowprops=dict(arrowstyle='-'))
ax.annotate('presa C8\n(cavo a 8)',(6,y0-wall-2),(20,-40),fontsize=8,arrowprops=dict(arrowstyle='->'))
ax.set_xlim(-18,112); ax.set_ylim(142,-44); ax.set_aspect('equal'); ax.set_title('Vista dall\'alto (coperchio tolto)',fontsize=12)
ax.legend(loc='lower left',bbox_to_anchor=(0,-0.13),ncol=2,fontsize=8,frameon=False); ax.set_xticks([]); ax.set_yticks([])
# ---------- SIDE SECTION (vista dal fianco sinistro, Y KiCad orizzontale) ----------
R(bx,y0-wall,y1+wall,0,H,fc='none',ec='k',lw=1.2)
R(bx,y0-wall,y1+wall,0,floor,fc='#cfcfcf',ec='k'); R(bx,y0-wall,y0,0,H,fc='#cfcfcf'); R(bx,y1,y1+wall,0,H,fc='#cfcfcf')
R(bx,y0-wall,y1+wall,H,H+lid,fc='#bbb',ec='k'); R(bx,68,120.5,H,H+lid,fc='#f0c060',ec='k'); bx.text(94,H+1.3,'sportello',ha='center',fontsize=8)
R(bx,-2.5,-0.5,floor,H,fc='#555')
for yy in (4,118.5): R(bx,yy-3.5,yy+3.5,floor,pcbz,fc='#999')
R(bx,0,122.5,pcbz,top,fc='#1d5a32')
R(bx,2,27.7,top,top+21.5,fc='#444'); bx.text(15,top+11,'IRM-10',color='w',ha='center',fontsize=8)
R(bx,-24,-3,floor,floor+21,fc='#2f6fb6',alpha=.8); bx.text(-13.5,floor+10,'18650',color='w',ha='center',fontsize=8)
R(bx,y0,y0+16,20-10.25,20+10.25,fc='none',ec='#111',ls='--',lw=1.2); bx.text(-15,34.5,'C8 (accanto alla batteria)',ha='center',fontsize=7)
R(bx,39,62,top,top+8.5,fc='#555',alpha=.5); R(bx,39,62,top+8.5,top+10.1,fc='#222'); R(bx,39,62,top+10.1,top+15,fc='#222',alpha=.4); bx.text(50,top+16.5,'PowerBoost',ha='center',fontsize=8)
R(bx,80,82.6,top,top+8.5,fc='#333'); R(bx,105.4,108,top,top+8.5,fc='#333')
R(bx,81.3,106.7,top+8.5,top+10.1,fc='#2a6fb0'); R(bx,83,106,top+10.1,top+13.3,fc='#2a6fb0',alpha=.5); bx.text(94,top+15,'DevKit C6',ha='center',fontsize=8)
for yy in (80.03,107.97): R(bx,yy-1.3,yy+1.3,top+8.5,top+22,fc='#7a3fb0',alpha=.6)
bx.text(80,top+24,'dupont',ha='center',fontsize=7,color='#7a3fb0')
R(bx,113.9,122.5,top,top+8.5,fc='#2a9d3a',alpha=.7); bx.text(118,top+4,'J9',ha='center',fontsize=7,color='w')
R(bx,8,30,top,top+9,fc='#2a9d3a',alpha=.7); bx.text(19,top+4.5,'fusibili/J1',ha='center',fontsize=7,color='w')
# battery wire in side view
bx.plot([-14,-6,-2,2,30,45],[floor+21,top+21,top+23,top+23,top+23,top+15],color='#e0201a',lw=2.2,label='cavo batteria (sopra la parete del vano)')
bx.plot([-20,-20,-3,-3,8],[22-12,top+4,top+4,top+3,top+3],color='#8b4513',lw=2.2,label='230 V presa → J1 (sotto il passaggio)')
bx.annotate('passaggio cavo batteria',(-1.5,top+21),(-30,H+10),fontsize=8,arrowprops=dict(arrowstyle='->'))
bx.annotate('passaggio fili 230 V',(-1.5,top+6),(-30,-8),fontsize=8,arrowprops=dict(arrowstyle='->'))
for z,t in [(floor,'fondo 2,4'),(pcbz,'PCB a 8,4'),(H,'coperchio a 42')]: bx.text(y1+wall+2,z,t,fontsize=7,va='center')
bx.set_xlim(-35,148); bx.set_ylim(-14,58); bx.set_aspect('equal'); bx.set_title('Sezione laterale (vista dal fianco sinistro)',fontsize=12)
bx.legend(loc='upper right',fontsize=8,frameon=False); bx.set_xticks([]); bx.set_yticks([])
plt.tight_layout(); plt.savefig('assembly.png',bbox_inches='tight')
