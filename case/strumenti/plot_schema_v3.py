"""Vista dall'alto della base v3 (orientamento d'uso: presa a destra, ESP a sinistra, antenna in alto)."""
import os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle

wall = 2.4; pcb_gap = 5.5; bay_in = 47
bw0 = -pcb_gap; bw1 = bw0 - 2
x0, x1, y0, y1 = -18, 93, bw1 - bay_in, 122.5 + 12
part_kx, sep_x1 = 13, 84

f, ax = plt.subplots(figsize=(12, 8.5), dpi=110)
T = lambda kx, ky: (-ky, -kx)
def R(a, b, c, d, **k): ax.add_patch(Polygon([T(a, c), T(b, c), T(b, d), T(a, d)], closed=True, **k))
def C(x, y, r, **k): ax.add_patch(Circle(T(x, y), r, **k))
def txt(x, y, s, **k): ax.text(*T(x, y), s, ha='center', va='center', **k)

R(x0-wall, x1+wall, y0-wall, y1+wall, fc='#ddd', ec='k'); R(x0, x1, y0, y1, fc='white', ec='k')
R(x0, sep_x1, bw1, bw0, fc='k'); R(part_kx, part_kx+2, y0, bw1, fc='k')
txt(50, (y0+bw1)/2, 'vano libero', fontsize=10, color='#666', rotation=90)
R(0, 92, 0, 122.5, fc='#cfe8cf', ec='g', alpha=.5)
cov = [(x0+.3, y0+.3), (12.7, y0+.3), (12.7, -5.2), (80, -5.2), (80, 30.6), (x0+.3, 30.6)]
ax.add_patch(Polygon([T(*p) for p in cov], closed=True, fc='orange', alpha=.25, ec='darkorange', lw=1.5, ls='--'))
txt(40, 14, 'copertura 230 V', fontsize=8, color='saddlebrown')
R(0, 12, y0, y0+14, fc='#333'); txt(6, y0+7, 'C8', color='w', fontsize=7, rotation=90)
R(-7, -1, bw1, bw0, fc='lime', ec='g')
R(1.5, 53.3, 81.3, 106.7, fc='#99f', alpha=.4); txt(27, 94, 'DevKit', fontsize=8)
R(-6.4, 1.5, 83.2, 104.8, fc='#99f', alpha=.25)
for p in [(x0+2.8, y0+2.8), (x0+2.8, 24), (40, bw0+2.3), (72, bw0+2.3)]: C(*p, 2.8, fc='orange', ec='darkorange')
for h in [(4, 3.5), (88, 3.5), (4, 119), (88, 119)]: C(*h, 3.5, fc='c')
R(x1, x1+wall, 39.5, 64, fc='r'); R(x1, x1+wall, 76, 98.5, fc='r'); R(x1, x1+wall, 67.8, 74.8, fc='m')
R(6, 63, y1, y1+wall, fc='r')
ok = (-54.5-7.5)/2 + 2
R(x1, x1+wall, ok-12, ok+12, fc='c'); R(x1-3.4, x1-2.2, ok-13.65, ok+13.65, fc='navy'); txt(x1-9, ok, 'OLED', fontsize=8)
for ky in (y0+6, y1-6): R(x1+wall, x1+wall+10, ky-5, ky+5, fc='#bbb', ec='k')
txt(x0-wall-4, (y0+y1)/2, 'cerniera', fontsize=9)
txt(x1+wall+6, (y0+y1)/2, 'morsetti / SW1', fontsize=9)
ax.set_xlim(-y1-8, -y0+8); ax.set_ylim(-x1-16, -x0+12); ax.set_aspect('equal'); ax.axis('off')
plt.title('Scatola v3 (senza UPS): vista dall\'alto della base')
plt.tight_layout()
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v3', 'v3_schema.png')
plt.savefig(out); print(out)
